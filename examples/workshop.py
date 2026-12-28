"""Pack a single row of virtual props. All sizes are in millimetres."""
from decimal import Decimal
from itertools import product
import argparse
import json
from urllib.request import Request, urlopen

URL = "https://horrd.com/models/service-stations/models.json"
NAMES = ("Tire rack", "Tire changer", "Air compressor")


def layouts(data, width, depth, gap):
    if data["license"] != "CC0-1.0" or min(width, depth) <= 0 or gap < 0:
        raise ValueError("Check the collection license, rectangle and gap")
    models = []
    for name in NAMES:
        model, = [m for m in data["models"] if m["name"] == name]
        if model["license"] != "CC0-1.0":
            raise ValueError(name)
        size = model["measurementsMm"]
        pair = tuple(Decimal(str(size[k])) for k in ("width", "depth"))
        if min(pair) <= 0:
            raise ValueError(name)
        models.append(pair)

    for turns in product((0, 90), repeat=len(models)):
        boxes = [pair[::-1] if turn else pair for pair, turn in zip(models, turns)]
        used = sum(w for w, d in boxes) + (len(boxes) + 1) * gap
        deepest = max(d for w, d in boxes)
        if used <= width and deepest <= depth:
            yield turns, used, deepest


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for flag, default in [("width", 4000), ("depth", 1500), ("gap", 100)]:
        parser.add_argument("--" + flag, type=Decimal, default=Decimal(default))
    args = parser.parse_args()
    request = Request(URL, headers={"User-Agent": "Horrd-Examples/1.0", "Accept": "application/json"})
    with urlopen(request, timeout=30) as response:
        data = json.load(response, parse_float=Decimal)
    print(" / ".join(NAMES))
    options = list(layouts(data, **vars(args)))
    for turns, used, deepest in options:
        print(turns, "degrees", used, "mm wide,", deepest, "mm deep,",
              args.width - used, "mm spare width")
    if not options:
        print("No fit for this row.")
