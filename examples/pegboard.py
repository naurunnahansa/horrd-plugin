"""Plan a garage scene using CC0 model measurements. All distances are in mm."""
import argparse
import json
from urllib.request import Request, urlopen

URL = "https://horrd.com/models/utility/models.json"


def layout(catalog, wall=3000, panels=3, gap=20):
    if wall <= 0 or panels <= 0 or gap < 0:
        raise ValueError("Use positive width and panel count, and a nonnegative gap.")

    def model(number):
        key = f"universal-home-{number}-collection39-cc0"
        row, = [m for m in catalog["models"] if m["id"] == key]
        if row["license"] != "CC0-1.0" or row["page"] != "https://horrd.com/asset/" + key:
            raise ValueError("Check the source or license for " + key)
        for value in (row["measurementsMm"]["width"], row["glb"]["bytes"], row["triangles"]):
            if type(value) not in (float, int) or not 0 < value < float("inf"):
                raise ValueError("Invalid measurements for " + key)
        return row

    bench, chest, board = parts = [model(i) for i in (961, 962, 963)]
    b, c, p = [m["measurementsMm"]["width"] for m in parts]
    floor = b + 50 + c
    span = panels * p + (panels - 1) * gap
    if floor > wall:
        raise ValueError(f"Floor row exceeds the wall by {floor - wall:g} mm.")
    if span > b:
        raise ValueError(f"Panel row exceeds the workbench by {span - b:g} mm.")
    left = (wall - floor) / 2
    first = left + (b - span) / 2 + p / 2
    return {
        "wall_end_margin_mm": left,
        "bench_center_mm": left + b / 2,
        "chest_center_mm": left + b + 50 + c / 2,
        "panel_span_mm": span,
        "panel_end_margin_mm": (b - span) / 2,
        "panel_centers_mm": [first + i * (p + gap) for i in range(panels)],
        "unique_glb_bytes": sum(m["glb"]["bytes"] for m in parts),
        "instance_triangles": sum(m["triangles"] for m in parts) + (panels - 1) * board["triangles"],
        "sources": [m["page"] for m in parts],
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--wall", type=int, default=3000)
    parser.add_argument("--panels", type=int, default=3)
    parser.add_argument("--gap", type=int, default=20)
    args = parser.parse_args()
    request = Request(URL, headers={"User-Agent": "Horrd-Examples/1.0", "Accept": "application/json"})
    with urlopen(request, timeout=45) as response:
        catalog = json.load(response)
    try:
        print(json.dumps(layout(catalog, **vars(args)), indent=2))
    except ValueError as error:
        parser.error(str(error))
