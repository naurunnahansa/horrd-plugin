"""Create a CC0 prop list from Horrd's CSV. No GLBs are downloaded."""
import argparse
import csv
import io
import json
import re
from pathlib import Path
from urllib.request import Request, urlopen

CATALOG = "https://horrd.com/models/models.csv"
CORE = (
    "universal-city-h104-dental-chair-cc0",
    "universal-city-h094-rolling-stool-cc0",
    "universal-city-h003-three-tier-service-cart-cc0",
    "universal-city-h006-wall-soap-dispenser-cc0",
)
MONITOR = "universal-city-h105-patient-monitor-cc0"


def select(text, ids, max_bytes, max_triangles):
    rows = {}
    for row in csv.DictReader(io.StringIO(text)):
        key = row["id"]
        if key not in ids:
            continue
        if key in rows or row["license"] != "CC0-1.0":
            raise ValueError(f"Duplicate ID or unexpected license for {key}")
        if row["page"] != "https://horrd.com/asset/" + key:
            raise ValueError(f"Unexpected model page for {key}")
        if not re.fullmatch("[0-9a-f]{64}", row["glb_sha256"]):
            raise ValueError(f"Invalid SHA-256 field for {key}")
        if min(int(row[k]) for k in ("glb_bytes", "triangles")) <= 0:
            raise ValueError(f"Invalid size or triangle count for {key}")
        rows[key] = {k: row[k] for k in ("id", "name", "license", "page", "glb_sha256")}
        rows[key].update(glb_bytes=int(row["glb_bytes"]), triangles=int(row["triangles"]))
    missing = sorted(set(ids) - rows.keys())
    if missing:
        raise ValueError(f"Missing from catalog: {missing}")
    models = [rows[key] for key in ids]
    size = sum(m["glb_bytes"] for m in models)
    triangles = sum(m["triangles"] for m in models)
    return dict(models=models, glb_bytes=size, triangles=triangles,
                bytes_left=max_bytes-size, triangles_left=max_triangles-triangles,
                fits=size <= max_bytes and triangles <= max_triangles)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--csv", type=Path, help="Use a local catalog instead of the live CSV")
    parser.add_argument("--monitor", action="store_true", help="Include the patient monitor")
    parser.add_argument("--max-bytes", type=int, default=21_000_000)
    parser.add_argument("--max-triangles", type=int, default=180_000)
    args = parser.parse_args()
    if args.csv:
        text = args.csv.read_text(encoding="utf-8-sig")
    else:
        with urlopen(Request(CATALOG, headers={"User-Agent": "Horrd-Clinic-Example/1.0"}), timeout=30) as response:
            text = response.read().decode("utf-8-sig")
    ids = CORE + (MONITOR,) if args.monitor else CORE
    print(json.dumps(select(text, ids, args.max_bytes, args.max_triangles), indent=2))
