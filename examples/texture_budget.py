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
    feasible = ((w, b) for w, b in pairs if w[1] + b[1] <= budget)
    def score(pair):
        w, b = pair
        first, second = (w, b) if priority == "wood" else (b, w)
        return first[0], second[0], -w[1] - b[1]
    return max(feasible, key=score, default=None)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--bytes", type=int, default=28_000_000)
    parser.add_argument("--priority", choices=["wood", "brick"], default="wood")
    args = parser.parse_args()
    if args.bytes < 1:
        parser.error("Supply a positive source byte limit")
    records = [read_record(key) for key in ("acg-wood001", "ph-brick_wall_001")]
    pair = select(*records, args.bytes, args.priority)
    if pair is None:
        raise SystemExit("No pair with known source sizes fits this budget.")
    for record, (_, size, label) in zip(records, pair):
        print(f"{record['title']} · {label} · {size:,} source bytes")
        print(record["page"])
        print(record["author"], record["original"], record["license"])
    total = sum(option[1] for option in pair)
    print(f"{total:,} source bytes · {args.bytes - total:,} remaining")
