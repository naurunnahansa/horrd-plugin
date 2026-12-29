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


def complete_export(data):
    """Fill the known export gap only for the matching public catalog revision."""
    path = Path(__file__).resolve().parents[1] / "references" / "atlas.json"
    if not path.is_file() or not data["models"]:
        return data, 0
    supplement = json.loads(path.read_bytes())
    if data["revision"] != supplement["revision"]:
        return data, 0
    seen = {row["id"] for row in data["models"]}
    added = []
    for row in supplement["models"]:
        key = row["id"]
        if (key.startswith("horrd-atlas-") and key not in seen
                and row["license"] == "CC0-1.0"
                and row["page"] == "https://horrd.com/asset/" + key):
            added.append(row)
            seen.add(key)
    return dict(data, models=data["models"] + added), len(added)


def shortlist(data, query, limits, limit=5, *, exact=False):
    if exact:
        names = {name.strip().casefold(): name.strip() for name in ([query] if isinstance(query, str) else query)}
        if not names or "" in names:
            raise ValueError("Provide complete model names")
        missing = names.copy()
    else:
        terms = query.casefold().split()
        if not terms:
            raise ValueError("Provide a model name or keyword")
    for value in limits.values():
        positive(value)
    alternatives = {}
    found = []
    matches = 0
    for row in data["models"]:
        if row["license"] != "CC0-1.0":
            continue
        title = row["name"].casefold()
        if exact:
            if title not in names:
                continue
            missing.pop(title, None)
        elif not all(t in title for t in terms):
            continue
        key = row["id"]
        if not re.fullmatch(r"[a-z0-9_-]+", key) or row["page"] != "https://horrd.com/asset/" + key:
            raise ValueError("Unexpected model page")
        values = {axis: positive(row["measurementsMm"][axis]) for axis in AXES}
        values.update(bytes=positive(row["glb"]["bytes"]), triangles=positive(row["triangles"]))
        matches += 1
        missed = [k for k, v in limits.items() if values[k] > v]
        if len(missed) == 1:
            axis = missed[0]
            rank = (values[axis], values["bytes"], values["triangles"], row["page"])
            if axis not in alternatives or rank < alternatives[axis][0]:
                alternatives[axis] = (rank, dict(
                    constraint=axis, unit="mm" if axis in AXES else axis,
                    requested=limits[axis], minimum=values[axis],
                    name=row["name"], page=row["page"], license=row["license"]))
        if not missed:
            found.append(dict(name=row["name"], page=row["page"], license=row["license"],
                              dimensionsMm={axis: values[axis] for axis in AXES},
                              glbBytes=values["bytes"], triangles=values["triangles"]))
    found.sort(key=lambda x: (x["glbBytes"], x["triangles"], x["page"]))
    answer = dict(revision=data["revision"], nameMatchesCC0=matches, fits=len(found),
                  results=found[:positive(limit)])
    if exact:
        answer["unmatchedNamesCC0"] = list(missing.values())
    if not found and alternatives:
        answer["singleLimitAlternatives"] = [alternatives[k][1] for k in sorted(alternatives)]
    return answer


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    selection = parser.add_mutually_exclusive_group(required=True)
    selection.add_argument("query", nargs="?", help="Words to find in a model name")
    selection.add_argument("--exact", action="append", metavar="NAME",
                           help="Complete model name, ignoring case. Repeat to compare alternatives.")
    for axis in AXES:
        parser.add_argument("--" + axis, type=float, help="Maximum in mm")
    for field in ("bytes", "triangles"):
        parser.add_argument("--" + field, type=int, help="Maximum per model")
    parser.add_argument("--limit", type=int, default=5)
    parser.add_argument("--manifest", type=Path, help="Local models.json for offline use")
    args = parser.parse_args()
    limits = {k: vars(args)[k] for k in (*AXES, "bytes", "triangles") if vars(args)[k] is not None}
    added = 0
    if args.manifest:
        catalog = json.loads(args.manifest.read_bytes())
    else:
        with urlopen(Request(CATALOG, headers={"User-Agent": "Horrd-Model-Fit/1.0", "Accept": "application/json"}), timeout=20) as response:
            catalog = json.load(response)
        catalog, added = complete_export(catalog)
    answer = shortlist(catalog, args.exact or args.query, limits, args.limit, exact=bool(args.exact))
    if added:
        answer["supplementalAtlasRows"] = added
    print(json.dumps(answer, indent=2))
