"""Find individual CC0 GLBs under 2 MB that fit an upright space. Python 3.9+."""
import argparse
import json
from math import isfinite
from pathlib import Path
from urllib.request import Request, urlopen

URL = "https://horrd.com/models/small-glb/models.json"


def shortlist(data, space, max_triangles=None):
    if len(space) != 3 or not all(isfinite(n) and n > 0 for n in space):
        raise ValueError("Use three positive, finite dimensions in millimetres")
    if max_triangles is not None and max_triangles < 0:
        raise ValueError("Triangle budget must be nonnegative")
    width, depth, height = space
    matches = []
    for row in data["models"]:
        if row["license"] != "CC0-1.0" or not 0 < row["glb"]["bytes"] < 2_000_000:
            continue
        if max_triangles is not None and row["triangles"] > max_triangles:
            continue
        size = row["measurementsMm"]
        w, d, h = (size[key] for key in ("width", "depth", "height"))
        if not all(isfinite(n) and n > 0 for n in (w, d, h)) or h > height:
            continue
        for angle, x, z in ((0, w, d), (90, d, w)):
            if x <= width and z <= depth:
                matches.append(dict(name=row["name"], page=row["page"], yawDegrees=angle,
                                    occupiedMm=[x, z, h], glbBytes=row["glb"]["bytes"],
                                    triangles=row["triangles"]))
                break
    return {"revision": data["revision"], "spaceMm": space,
            "matches": sorted(matches, key=lambda m: (m["glbBytes"], m["page"]))}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("space", nargs=3, type=float, metavar="MM", help="Width depth height")
    parser.add_argument("--max-triangles", type=int)
    parser.add_argument("--manifest", type=Path, help="Read a local models.json instead")
    args = parser.parse_args()
    request = Request(URL, headers={"User-Agent": "Horrd-Fit-Example/1.0"})
    with (args.manifest.open("rb") if args.manifest else urlopen(request, timeout=30)) as source:
        catalog = json.load(source)
    print(json.dumps(shortlist(catalog, args.space, args.max_triangles), indent=2))
