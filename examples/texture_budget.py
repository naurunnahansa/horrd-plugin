"""Choose two texture sets by advertised source bytes. No file downloads."""
import argparse
import itertools
import json
import re
from urllib.request import Request, urlopen


def read_record(asset_id):
    url = "https://horrd.com/v1/assets/" + asset_id
    with urlopen(Request(url, headers={"User-Agent": "Horrd-TextureBudget/1.0"}), timeout=20) as response:
        record = json.load(response)
    if (record["id"], record["kind"], record["license"]) != (asset_id, "Texture", "CC0-1.0"):
        raise ValueError("Check the asset type and license before continuing")
    return record


def choices(record):
    for label, file in record["files"].items():
        match = re.fullmatch(r"([1-9][0-9]*)K ZIP", label)
        size = file.get("sourceBytes")
        if match and type(size) is int and size > 0 and file.get("resolution") == label.split()[0]:
            yield int(match[1]), size, label


def select(wood, brick, budget, priority):
    # Compare resolution labels, breaking ties in favour of smaller sources.
    pairs = itertools.product(choices(wood), choices(brick))
    feasible = (pair for pair in pairs if pair[0][1] + pair[1][1] <= budget)
    def score(pair):
        first, second = pair if priority in ("wood", "foil") else pair[::-1]
        return first[0], second[0], -first[1] - second[1]
    return max(feasible, key=score, default=None)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--bytes", type=int, default=28_000_000)
    scenes = {
        "worktop": {"wood": "acg-wood001", "brick": "ph-brick_wall_001"},
        "metal": {"foil": "acg-foil001", "panel": "acg-metal050a"},
    }
    parser.add_argument("--scene", choices=scenes, default="worktop")
    parser.add_argument("--priority", help="Closest surface. Use wood or brick for worktop, foil or panel for metal.")
    args = parser.parse_args()
    if args.bytes < 1:
        parser.error("Supply a positive source byte limit")
    surfaces = scenes[args.scene]
    priority = args.priority or next(iter(surfaces))
    if priority not in surfaces:
        parser.error("Choose a surface from " + ", ".join(surfaces))
    records = [read_record(key) for key in surfaces.values()]
    pair = select(*records, args.bytes, priority)
    if pair is None:
        raise SystemExit("No pair with known source sizes fits this budget.")
    for record, (_, size, label) in zip(records, pair):
        print(f"{record['title']} · {label} · {size:,} source bytes")
        print(record["page"])
        print(record["author"], record["original"], record["license"])
    total = sum(option[1] for option in pair)
    print(f"{total:,} source bytes · {args.bytes - total:,} remaining")
