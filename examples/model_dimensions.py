"""Resolve Horrd model IDs to physical bounds without downloading 3D files."""
import argparse
import json
import math
from pathlib import Path
from urllib.request import urlopen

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


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ids", nargs="+")
    parser.add_argument("--manifest", type=Path, help="Path to a saved Horrd models.json")
    args = parser.parse_args()
    try:
        with (args.manifest.open("rb") if args.manifest else urlopen(CATALOG, timeout=30)) as stream:
            print(json.dumps(dimensions(json.load(stream), args.ids), indent=2))
    except (KeyError, ValueError, OSError, TypeError) as exc:
        parser.error(str(exc))
