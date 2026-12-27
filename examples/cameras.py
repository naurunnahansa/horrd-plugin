"""Choose the most distinct camera scans within a GLB byte budget, offline."""
import argparse
import json
from pathlib import Path


def choose(rows, budget, required=""):
    ordered = sorted(rows, key=lambda r: r["glb_bytes"])
    selected = []
    if required:
        matches = [r for r in ordered if required.casefold() in r["title"].casefold()]
        if len(matches) != 1:
            raise ValueError("Use a title fragment matching exactly one camera.")
        hero = matches[0]
        if hero["glb_bytes"] > budget:
            raise ValueError(f"Required model needs {hero['glb_bytes']:,} bytes.")
        selected.append(hero)
        ordered.remove(hero)
        budget -= hero["glb_bytes"]
    for row in ordered:
        if row["glb_bytes"] > budget:
            break
        selected.append(row)
        budget -= row["glb_bytes"]
    return selected


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("budget", type=int, help="Maximum combined GLB bytes")
    parser.add_argument("--include", default="", help="Require a camera by title fragment")
    args = parser.parse_args()
    if args.budget < 0:
        parser.error("Use a nonnegative budget.")
    path = Path(__file__).resolve().parents[1] / "docs" / "cameras.json"
    rows = json.loads(path.read_text(encoding="utf-8"))["cameras"]
    try:
        picked = choose(rows, args.budget, args.include)
    except ValueError as error:
        parser.error(str(error))
    total = sum(row["glb_bytes"] for row in picked)
    print(f"{len(picked)} cameras, {total:,} bytes, {args.budget - total:,} left")
    for row in picked:
        print(row["title"], row["page"])
