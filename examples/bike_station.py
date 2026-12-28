"""Compare CC0 GLB choices without downloading the models. Python 3.9+."""
import argparse
import json
from pathlib import Path
from urllib.request import Request, urlopen

MANIFEST = "https://horrd.com/models/models.json"
FIXTURES = (
    "universal-city-h183-bike-share-dock-cc0",
    "universal-city-h184-bicycle-repair-stand-cc0",
)
BIKES = (
    "universal-city-h352-step-through-city-bicycle-cc0",
    "universal-city-h353-front-cargo-bicycle-cc0",
    "universal-city-h354-e-bike-cc0",
)


def compare(catalog, copies, max_bytes, max_triangles):
    if copies < 1 or min(max_bytes, max_triangles) < 0:
        raise ValueError("Use at least one bike and nonnegative limits")
    models = {}
    for row in catalog["models"]:
        key = row["id"]
        if key not in FIXTURES + BIKES:
            continue
        if key in models or row["license"] != "CC0-1.0":
            raise ValueError(f"Duplicate ID or unexpected license for {key}")
        if any(type(n) is not int or n <= 0 for n in (row["triangles"], row["glb"]["bytes"])):
            raise ValueError(f"Invalid measurements for {key}")
        models[key] = row
    missing = set(FIXTURES + BIKES) - models.keys()
    if missing:
        raise ValueError(f"Review the selection. Missing IDs: {sorted(missing)}")

    plans = []
    for bike in BIKES:
        counts = {**dict.fromkeys(FIXTURES, 1), bike: copies}
        # Assume one GLB fetch per ID and all copies visible at full detail.
        size = sum(models[key]["glb"]["bytes"] for key in counts)
        triangles = sum(models[key]["triangles"] * n for key, n in counts.items())
        plans.append({
            "bike": models[bike]["name"],
            "glb_bytes": size,
            "triangles": triangles,
            "fits": size <= max_bytes and triangles <= max_triangles,
            "assets": [
                {"id": key, "copies": n, "page": models[key]["page"]}
                for key, n in counts.items()
            ],
        })
    return {"revision": catalog["revision"], "plans": plans}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--copies", type=int, default=3)
    parser.add_argument("--max-bytes", type=int, default=14_000_000)
    parser.add_argument("--max-triangles", type=int, default=211_000)
    parser.add_argument("--manifest", type=Path, help="Use a local copy of models.json")
    args = parser.parse_args()
    request = Request(MANIFEST, headers={"User-Agent": "Horrd-Examples/1.0", "Accept": "application/json"})
    with (args.manifest.open("rb") if args.manifest else urlopen(request, timeout=30)) as source:
        data = json.load(source)
    print(json.dumps(compare(data, args.copies, args.max_bytes, args.max_triangles), indent=2))
