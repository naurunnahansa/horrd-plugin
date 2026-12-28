"""Compare the 16 sofa models in sofa-fit.md using only public metadata."""
import argparse
import json
from pathlib import Path
from urllib.request import Request, urlopen

URL = "https://horrd.com/models/models.json"
IDS = {f"universal-home-{n}-textiles-cc0" for n in (141,142,143,144,145,146,149,150)}
IDS.update(f"universal-home-{n}-collection19-cc0" for n in (564,566,567,568,569,575,576,577))


def compare(catalog, width, depth, max_bytes):
    if min(width, depth, max_bytes) <= 0:
        raise ValueError("Use positive dimensions and file sizes")
    rows = [m for m in catalog["models"] if m["id"] in IDS and m["license"] == "CC0-1.0"]
    if {m["id"] for m in rows} != IDS or len(rows) != len(IDS):
        raise ValueError("The catalog has changed. Check IDs and licenses before comparing.")
    for m in sorted(rows, key=lambda model: model["glb"]["bytes"]):
        size = m["glb"]["bytes"]
        box = m["measurementsMm"]
        if 0 < size <= max_bytes and 0 < box["width"] <= width and 0 < box["depth"] <= depth:
            yield m


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("width_mm", type=int)
    parser.add_argument("depth_mm", type=int)
    parser.add_argument("max_bytes", type=int)
    parser.add_argument("--catalog", type=Path, help="Saved models.json for offline use")
    args = parser.parse_args()
    if args.catalog:
        data = json.loads(args.catalog.read_text(encoding="utf-8"))
    else:
        with urlopen(Request(URL, headers={"User-Agent": "Horrd-Sofa-Example/1"}), timeout=45) as response:
            data = json.load(response)
    matches = list(compare(data, args.width_mm, args.depth_mm, args.max_bytes))
    print(f"{len(matches)} of {len(IDS)} models fit")
    for model in matches:
        print(model["name"], model["glb"]["bytes"], "bytes", model["page"])
