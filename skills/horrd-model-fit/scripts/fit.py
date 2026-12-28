"""Shortlist CC0 models by name, bounding box and per-model budgets."""
import argparse
import json
import math
from pathlib import Path
import re
from urllib.request import Request, urlopen

CATALOG = "https://horrd.com/models/models.json"
AXES = ("width", "depth", "height")


def positive(value):
    if type(value) not in (int, float) or not math.isfinite(value) or value <= 0:
        raise ValueError("Expected a finite positive number")
    return value


def shortlist(data, query, limits, limit=5):
    terms = query.casefold().split()
    if not terms:
        raise ValueError("Provide a model name or keyword")
    for value in limits.values():
        positive(value)
    found = []
    matches = 0
    for row in data["models"]:
        if row["license"] != "CC0-1.0" or not all(t in row["name"].casefold() for t in terms):
            continue
        key = row["id"]
        if not re.fullmatch(r"[a-z0-9_-]+", key) or row["page"] != "https://horrd.com/asset/" + key:
            raise ValueError("Unexpected model page")
        values = {axis: positive(row["measurementsMm"][axis]) for axis in AXES}
        values.update(bytes=positive(row["glb"]["bytes"]), triangles=positive(row["triangles"]))
        matches += 1
        if all(values[k] <= v for k, v in limits.items()):
            found.append(dict(name=row["name"], page=row["page"], license=row["license"],
                              dimensionsMm={axis: values[axis] for axis in AXES},
                              glbBytes=values["bytes"], triangles=values["triangles"]))
    found.sort(key=lambda x: (x["glbBytes"], x["triangles"], x["page"]))
    return dict(revision=data["revision"], nameMatchesCC0=matches, fits=len(found),
                results=found[:positive(limit)])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("query")
    for axis in AXES:
        parser.add_argument("--" + axis, type=float, help="Maximum in mm")
    for field in ("bytes", "triangles"):
        parser.add_argument("--" + field, type=int, help="Maximum per model")
    parser.add_argument("--limit", type=int, default=5)
    parser.add_argument("--manifest", type=Path, help="Local models.json for offline use")
    args = parser.parse_args()
    limits = {k: vars(args)[k] for k in (*AXES, "bytes", "triangles") if vars(args)[k] is not None}
    if args.manifest:
        catalog = json.loads(args.manifest.read_bytes())
    else:
        with urlopen(Request(CATALOG, headers={"User-Agent": "Horrd-Model-Fit/1.0", "Accept": "application/json"}), timeout=20) as response:
            catalog = json.load(response)
    print(json.dumps(shortlist(catalog, args.query, limits, args.limit), indent=2))
