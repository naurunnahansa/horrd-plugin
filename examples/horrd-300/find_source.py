"""Find original URLs for unmodified GLBs and ZIPs from Horrd 300. No network."""
import argparse
import hashlib
import json
import stat
import sys
from pathlib import Path

MANIFEST_SHA256 = "63fd75458afe5b91f0794dd2028e96c767f254ec7b5df53e3b781433b0718e8a"
MANIFEST = Path(__file__).with_name("manifest.json")


def build_index(edition):
    """Index reviewed release bytes, independent of filenames."""
    index = {}
    for volume in edition["volumes"]:
        folder = volume["file"][:-4]
        group = {"volume": volume["file"], "collection": volume["name"]}
        archive = dict(group, status="exact_volume", count=len(volume["models"]),
                       license=edition["license"], url=edition["download"])
        index[(volume["bytes"], volume["sha256"])] = archive
        for model in volume["models"]:
            info = dict(group, status="exact_model", id=model["id"],
                        name=model["name"], category=model["category"],
                        member=folder + "/" + model["file"], license=edition["license"],
                        url="https://horrd.com/asset/" + model["id"])
            key = model["bytes"], model["sha256"]
            if key in index:
                raise ValueError("Duplicate release fingerprint")
            index[key] = info
    return index


def inspect(path, index, sizes):
    """Read a local regular file in chunks. Never unpack input ZIPs."""
    result = {"file": path.name}
    try:
        stat_result = path.stat()
        if not stat.S_ISREG(stat_result.st_mode):
            return dict(result, status="error", reason="Choose a regular file")
        result["bytes"] = size = stat_result.st_size
        if size not in sizes:
            return dict(result, status="unmatched")
        hasher = hashlib.sha256()
        with path.open("rb") as f:
            while True:
                chunk = f.read(1024 * 1024)
                if not chunk:
                    break
                hasher.update(chunk)
        sha = hasher.hexdigest()
        result["sha256"] = sha
        return {**result, **index.get((size, sha), {"status": "unmatched"})}
    except OSError:
        return dict(result, status="error", reason="Could not read this file")


def describe(row):
    label = repr(row["file"])
    if row["status"] == "error":
        return f"{label}  {row['reason']}"
    if row["status"] == "unmatched":
        return f"{label}  No exact match in this edition"
    if row["status"] == "exact_volume":
        return (f"{label}  Matches {row['volume']} ({row['count']} models)\n"
                f"  {row['url']}")
    return (f"{label}  {row['name']} ({row['license']})\n"
            f"  Archive  {row['volume']}\n"
            f"  Inside   {row['member']}\n"
            f"  Open the model page and choose Source ZIP\n  {row['url']}")


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Match unmodified Horrd 300 model files or original volumes offline.",
        epilog="Exit 0 for all matches, 1 for any unmatched input, 2 for errors.")
    parser.add_argument("files", nargs="+", type=Path, help="GLB or original volume ZIP")
    parser.add_argument("--json", action="store_true", help="Print one JSON array for scripts")
    args = parser.parse_args(argv)
    try:
        raw = MANIFEST.read_text(encoding="utf-8")
        if hashlib.sha256(raw.encode("utf-8")).hexdigest() != MANIFEST_SHA256:
            raise ValueError("Unexpected catalog")
        manifest = json.loads(raw)
        index = build_index(manifest)
        if manifest["license"] != "CC0-1.0" or len(index) != 304:
            raise ValueError("Unexpected edition")
    except (OSError, KeyError, TypeError, ValueError):
        parser.error("Keep the original manifest.json beside find_source.py")
    sizes = {k[0] for k in index}
    results = [inspect(p, index, sizes) for p in args.files]
    if args.json:
        print(json.dumps(results, ensure_ascii=True))
    else:
        for row in results:
            print(describe(row))
    return max({"exact_volume": 0, "exact_model": 0, "unmatched": 1,
                "error": 2}[r["status"]] for r in results)


if __name__ == "__main__":
    sys.exit(main())
