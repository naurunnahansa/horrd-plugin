"""Measure byte-identical embedded images shared by distinct GLB files, offline."""

import argparse
from collections import defaultdict
from functools import partial
from hashlib import sha256
import json
import os
from pathlib import Path
from struct import unpack_from
from zipfile import BadZipFile, ZipFile
import zlib

MIB = 1024 * 1024
MAX_FILE = 128 * MIB
MAX_JSON = 16 * MIB
MAX_TOTAL = 6 * 1024 * MIB
MAX_ENTRIES = 10000


def require(cond, message):
    if not cond:
        raise ValueError(message)


def integer(value, minimum=0):
    require(type(value) is int and value >= minimum, "invalid glTF index or size")
    return value


def payloads(raw):
    """Return one digest and byte length per physical image range."""
    require(len(raw) >= 20, "truncated GLB")
    magic, version, size, n, kind = unpack_from("<4sIII4s", raw)
    require((magic, version, size, kind) == (b"glTF", 2, len(raw), b"JSON"),
            "expected a GLB 2.0 file with a JSON chunk")
    pos = 20 + n
    require(n % 4 == 0 and n <= MAX_JSON and pos <= size, "invalid or oversized JSON chunk")
    doc = json.loads(raw[20:pos].decode("utf-8"))
    require(isinstance(doc, dict) and isinstance(doc.get("asset"), dict)
            and doc["asset"].get("version") == "2.0", "expected glTF 2.0 metadata")
    images = doc.get("images", [])
    views = doc.get("bufferViews", [])
    require(isinstance(images, list) and isinstance(views, list), "invalid image or buffer view list")
    require(len(images) <= MAX_ENTRIES, "too many image references")
    require(all(isinstance(im, dict) and "uri" not in im and "bufferView" in im for im in images),
            "only embedded bufferView images are supported, no URI images")
    if pos == size and not images:
        require(not doc.get("buffers"), "expected an embedded binary buffer")
        return []
    require(pos + 8 <= size, "missing binary chunk")
    length, kind = unpack_from("<I4s", raw, pos)
    start = pos + 8
    require(kind == b"BIN\0" and length % 4 == 0 and start + length == size,
            "expected one final binary chunk")
    buffers = doc.get("buffers")
    require(isinstance(buffers, list) and len(buffers) == 1 and isinstance(buffers[0], dict)
            and "uri" not in buffers[0], "expected one embedded buffer")
    used = integer(buffers[0].get("byteLength"), 1)
    require(0 <= length - used <= 3, "bad binary buffer length")
    spans = set()
    for image in images:
        i = integer(image.get("bufferView"))
        require(i < len(views) and isinstance(views[i], dict), "invalid image buffer view")
        view = views[i]
        require(integer(view.get("buffer")) == 0, "image references a different buffer")
        offset = integer(view.get("byteOffset", 0))
        end = offset + integer(view.get("byteLength"), 1)
        require(end <= used, "image extends past the buffer")
        spans.add((offset, end))
    keys = []
    previous = 0
    data = memoryview(raw)[start:]
    for offset, end in sorted(spans):
        require(offset >= previous, "partially overlapping image ranges")
        previous = end
        keys.append((sha256(data[offset:end]).hexdigest(), end - offset))
    return keys


def fail_walk(error):
    raise error


def files(paths):
    """Yield a short local label, size and opener, without extracting archives."""
    for number, path in enumerate(map(Path, paths), 1):
        require(not path.is_symlink(), "use real files and folders, not symbolic links")
        base = f"{number}/{path.name}"
        if path.is_dir():
            for here, dirs, names in os.walk(path, onerror=fail_walk):
                dirs.sort()
                for name in sorted(names):
                    item = Path(here) / name
                    if item.suffix.lower() == ".glb" and not item.is_symlink() and item.is_file():
                        label = base + "/" + item.relative_to(path).as_posix()
                        yield label, item.stat().st_size, partial(item.open, "rb")
        elif path.is_file() and path.suffix.lower() == ".zip":
            with ZipFile(path) as archive:
                require(len(archive.infolist()) <= MAX_ENTRIES, "too many ZIP entries")
                names = set()
                for entry in archive.infolist():
                    name = entry.filename
                    if entry.is_dir() or not name.lower().endswith(".glb"):
                        continue
                    require(name not in names, "duplicate GLB name in ZIP")
                    require(not entry.flag_bits & 1, "encrypted ZIP entry")
                    names.add(name)
                    yield base + "/" + name, entry.file_size, partial(archive.open, entry)
        else:
            require(path.is_file() and path.suffix.lower() == ".glb",
                    "provide local .glb files, directories or ZIPs")
            yield base, path.stat().st_size, partial(path.open, "rb")


def audit(paths, groups=False):
    sources = defaultdict(list)
    models = set()
    total = read = encoded = within = duplicates = 0
    for i, (name, size, opener) in enumerate(files(paths), 1):
        require(i <= MAX_ENTRIES, "too many GLBs")
        read += size
        require(size <= MAX_FILE and read <= MAX_TOTAL, "GLB input exceeds the byte limit")
        with opener() as stream:
            raw = stream.read(size + 1)
        require(len(raw) == size, "GLB size changed during read")
        digest = sha256(raw).digest()
        if digest in models:
            duplicates += 1
            continue
        models.add(digest)
        total += size
        try:
            keys = payloads(raw)
        except (ValueError, RecursionError) as exc:
            raise ValueError(f"{name!r}: {exc}") from exc
        unique = set(keys)
        bytes_here = sum(length for _, length in keys)
        encoded += bytes_here
        within += bytes_here - sum(length for _, length in unique)
        for key in unique:
            sources[key].append(name)
    require(total, "no GLB files found")
    shared = [(length * (len(names) - 1), code, length, names)
              for (code, length), names in sources.items() if len(names) > 1]
    repeated = sum(row[0] for row in shared)
    result = {
        "distinct_glbs": len(models),
        "skipped_identical_glbs": duplicates,
        "glb_bytes": total,
        "embedded_image_bytes": encoded,
        "distinct_images": len(sources),
        "images_in_multiple_glbs": len(shared),
        "repeated_within_glb_bytes": within,
        "repeated_across_glbs_bytes": repeated,
        "percent_of_glb_bytes_repeated_across_files": round(100 * repeated / total, 2),
    }
    if groups:
        result["groups"] = [{"sha256": code, "image_bytes": length, "repeated_bytes": extra,
                             "glbs": sorted(names)}
                            for extra, code, length, names in sorted(shared, key=lambda row: (-row[0], row[1]))]
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inputs", nargs="+", type=Path, help="trusted GLBs, directories or ZIP files")
    parser.add_argument("--groups", action="store_true", help="include matching image hashes and filenames")
    args = parser.parse_args()
    try:
        print(json.dumps(audit(args.inputs, args.groups), indent=2))
    except (ValueError, OSError, BadZipFile, RuntimeError, EOFError, zlib.error) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
