"""Count punctual light instances in a local GLB's default scene. Python 3.9+."""
import argparse
from collections import Counter
import json
from pathlib import Path
import struct


def inspect_glb(stream, scene=None):
    header = stream.read(20)
    if len(header) != 20:
        raise ValueError("Truncated GLB header")
    magic, version, total, length, kind = struct.unpack("<4sIII4s", header)
    if magic != b"glTF" or version != 2 or kind != b"JSON" or length > total - 20:
        raise ValueError("Expected a GLB 2.0 file with a JSON first chunk")
    if length > 64 * 1024 * 1024:
        raise ValueError("Metadata exceeds the 64 MiB inspection limit")
    chunk = stream.read(length)
    if len(chunk) != length:
        raise ValueError("Truncated JSON chunk")
    return light_counts(json.loads(chunk), scene)


def light_counts(doc, scene=None):
    def get(items, index):
        if type(index) is not int or not 0 <= index < len(items):
            raise ValueError("Invalid scene, node or light reference")
        return items[index]

    key = "KHR_lights_punctual"
    lights = doc.get("extensions", {}).get(key, {}).get("lights", [])
    selected = get(doc.get("scenes", []), doc.get("scene", 0) if scene is None else scene)
    todo = list(selected.get("nodes", []))
    counts = Counter()
    seen = set()
    while todo:
        index = todo.pop()
        node = get(doc.get("nodes", []), index)
        if index in seen:
            raise ValueError("Cycle or repeated scene node")
        seen.add(index)
        todo.extend(node.get("children", []))
        ext = node.get("extensions", {})
        if key in ext:
            light = get(lights, ext[key]["light"])
            if light["type"] not in ("point", "spot", "directional"):
                raise ValueError("Unknown light type")
            counts[light["type"]] += 1
    return counts


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("files", type=Path, nargs="+")
    parser.add_argument("--scene", type=int, help="Override the default zero-based scene index")
    args = parser.parse_args()
    for path in args.files:
        try:
            with path.open("rb") as stream:
                counts = inspect_glb(stream, args.scene)
        except (OSError, ValueError, KeyError, TypeError, AttributeError, RecursionError) as exc:
            parser.error(f"{path}: {exc}")
        print(f"{path.name}: {sum(counts.values())} lights "
              f"({counts['point']} point, {counts['spot']} spot, {counts['directional']} directional)")
