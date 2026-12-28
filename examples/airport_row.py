"""Plan a row of airport props using only the public measurement manifest."""
import argparse
from decimal import Decimal
import json
import re
from pathlib import Path
from urllib.request import Request, urlopen

from model_dimensions import scene_plan

CATALOG = "https://horrd.com/models/commercial-interiors/models.json"
DESK = "universal-city-h188-check-in-desk-cc0"
CART = "universal-city-h111-airport-baggage-trolley-cc0"
GATE = "universal-city-h087-glass-speed-gate-cc0"


def plan(data, width_mm=5000, gap_mm=150, triangles=150000, max_bytes=14000000):
    limits = (width_mm, gap_mm, triangles, max_bytes)
    if any(type(n) is not int or not 0 <= n <= 10**12 for n in limits):
        raise ValueError("Enter whole numbers from zero to 10^12 for all limits")
    # Require one of each asset before adding copies. Reuse the same GLB.
    result = scene_plan(data, [DESK, CART, GATE])
    desk, cart, gate = result["models"]
    rows = {m["id"]: m for m in data["models"]}
    for entry in result["models"]:
        row = rows[entry["id"]]
        if row["page"] != "https://horrd.com/asset/" + row["id"]:
            raise ValueError("Unexpected model page")
        if not re.fullmatch(r"[a-f0-9]{64}", entry["glbSha256"]):
            raise ValueError("Invalid GLB checksum")
    dw, cw, gw = (Decimal(str(rows[key]["measurementsMm"]["width"]))
                  for key in (DESK, CART, GATE))
    pitch = cw + gap_mm
    base_width = dw + gw + gap_mm
    base_triangles = desk["trianglesPerCopy"] + gate["trianglesPerCopy"]
    by_width = max(0, int((width_mm - base_width) // pitch))
    by_mesh = max(0, (triangles - base_triangles) // cart["trianglesPerCopy"])
    if result["uniqueGlbBytes"] > max_bytes or min(by_width, by_mesh) < 1:
        raise ValueError(f"One of each requires {base_width + pitch} mm, "
                         f"{result['placedCatalogTriangles']} triangles and "
                         f"{result['uniqueGlbBytes']} GLB bytes")
    copies = min(by_width, by_mesh)
    used = base_width + copies * pitch
    cart["copies"] = copies
    result.update(placements=2 + copies,
                  placedCatalogTriangles=base_triangles + copies * cart["trianglesPerCopy"],
                  maxTrolleysByWidth=by_width, maxTrolleysByTriangles=by_mesh,
                  spanMm=float(used), unusedWidthMm=float(width_mm - used),
                  depthMm=max(rows[k]["measurementsMm"]["depth"] for k in (DESK, CART, GATE)),
                  centersMm={"deskX": float(dw / 2),
                             "firstTrolleyX": float(dw + gap_mm + cw / 2),
                             "trolleyStepX": float(pitch), "gateX": float(used - gw / 2)})
    return result


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--width-mm", type=int, default=5000)
    cli.add_argument("--gap-mm", type=int, default=150)
    cli.add_argument("--triangles", type=int, default=150000)
    cli.add_argument("--max-bytes", type=int, default=14000000)
    cli.add_argument("--manifest", type=Path, help="Local commercial-interiors/models.json")
    args = cli.parse_args()
    try:
        request = Request(CATALOG, headers={"User-Agent": "Horrd-Examples/1.0", "Accept": "application/json"})
        with (args.manifest.open("rb") if args.manifest else urlopen(request, timeout=30)) as stream:
            print(json.dumps(plan(json.load(stream), args.width_mm, args.gap_mm,
                                  args.triangles, args.max_bytes), indent=2))
    except (KeyError, ValueError, TypeError, OSError) as error:
        cli.error(str(error))
