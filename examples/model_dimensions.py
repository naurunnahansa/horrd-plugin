"""Resolve Horrd model IDs to physical bounds without downloading 3D files."""
import argparse
from collections import Counter
import re
import json
import math
from pathlib import Path
from urllib.request import Request, urlopen

CATALOG = "https://horrd.com/models/models.json"


def dimensions(data, ids):
    by_id = {row["id"]: row for row in data["models"]}
    if len(by_id) != len(data["models"]):
        raise ValueError("Duplicate catalog ID")
    results = []
    for asset_id in ids:
        if asset_id not in by_id:
            raise ValueError(f"No measured model for {asset_id}")
        row = by_id[asset_id]
        if row["license"] != "CC0-1.0":
            raise ValueError(f"Check license for {asset_id}")
        mm = row["measurementsMm"]
        axes = [mm[key] for key in ("width", "depth", "height")]
        if not all(type(x) in (int, float) and math.isfinite(x) and x > 0 for x in axes):
            raise ValueError(f"Invalid dimensions for {asset_id}")
        w, d, h = (x / 1000 for x in axes)
        results.append(dict(id=asset_id, widthM=w, depthM=d, heightM=h,
                            yUpSizeM=[w, h, d], page=row["page"],
                            glbSha256=row["glb"]["sha256"]))
    return {"revision": data["revision"], "models": results}


def scene_plan(data, ids):
    """Each occurrence is one placement. Build preview URLs without fetching images."""
    counts = Counter(ids)
    if not counts or any(not isinstance(key, str) or not re.fullmatch(r"[a-z0-9_-]+", key)
                         for key in counts):
        raise ValueError("Provide public model IDs only")
    keys = list(counts)
    result = dimensions(data, keys)
    rows = {row["id"]: row for row in data["models"]}
    total_bytes = total_triangles = 0
    for item in result["models"]:
        key = item["id"]
        row = rows[key]
        size, triangles = row["glb"]["bytes"], row["triangles"]
        if not all(type(n) is int and n > 0 for n in (size, triangles)):
            raise ValueError(f"Invalid catalog size or triangles for {key}")
        item.update(copies=counts[key], glbBytes=size, trianglesPerCopy=triangles)
        total_bytes += size
        total_triangles += counts[key] * triangles
    result.update(placements=sum(counts.values()), uniqueGlbBytes=total_bytes,
                  placedCatalogTriangles=total_triangles, contactSheets=[
                      "https://horrd.com/v1/contact-sheet?ids=" + ",".join(keys[i:i + 12])
                      for i in range(0, len(keys), 12)])
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ids", nargs="+")
    parser.add_argument("--scene", action="store_true", help="Count copies and build preview links")
    parser.add_argument("--manifest", type=Path, help="Path to a saved Horrd models.json")
    args = parser.parse_args()
    try:
        request = Request(CATALOG, headers={"User-Agent": "Horrd-Examples/1.0", "Accept": "application/json"})
        with (args.manifest.open("rb") if args.manifest else urlopen(request, timeout=30)) as stream:
            lookup = scene_plan if args.scene else dimensions
            print(json.dumps(lookup(json.load(stream), args.ids), indent=2))
    except (KeyError, ValueError, OSError, TypeError) as exc:
        parser.error(str(exc))
