"""Fit a row of GLBs on a rectangular surface with as few quarter turns as possible."""
import argparse
from decimal import Decimal
import json
from pathlib import Path
from urllib.request import urlopen

from model_dimensions import CATALOG, scene_plan


def layout(data, ids, width, depth, gap=0, height=None):
    width, depth, gap = (Decimal(str(v)) for v in (width, depth, gap))
    if not all(v.is_finite() for v in (width, depth, gap)) or min(width, depth) <= 0 or gap < 0:
        raise ValueError("Use positive width and depth and a nonnegative gap in mm")
    ids = list(ids)
    result = scene_plan(data, ids)
    sizes = {row["id"]: row["measurementsMm"] for row in data["models"]}
    if height is not None:
        limit = Decimal(str(height))
        if not limit.is_finite() or limit <= 0:
            raise ValueError("Use a positive usable height in mm")
        # A quarter turn about the up axis preserves each model's height.
        tallest = max(ids, key=lambda key: sizes[key]["height"])
        used_height = Decimal(str(sizes[tallest]["height"]))
        if used_height > limit:
            raise ValueError(f"{tallest} needs {used_height} mm of height (short by {used_height - limit} mm)")
        result.update(usedHeightMm=float(used_height), overheadMm=float(limit - used_height))
    boxes, savings = [], []
    for i, key in enumerate(ids):
        w, d = (Decimal(str(sizes[key][axis])) for axis in ("width", "depth"))
        if min(w, d) > depth:
            raise ValueError(f"{key} needs at least {min(w, d)} mm of depth")
        if d > depth:
            boxes.append((d, w, 90))
        else:
            boxes.append((w, d, 0))
            if d < w <= depth:
                savings.append((w - d, i))

    used = sum(w for w, _, _ in boxes) + gap * (len(ids) - 1)
    # Each optional turn costs one rotation. Largest savings first minimizes turns.
    for saved, i in sorted(savings, key=lambda pair: -pair[0]):
        if used <= width:
            break
        w, d, _ = boxes[i]
        boxes[i] = (d, w, 90)
        used -= saved
    if used > width:
        raise ValueError(f"This row needs at least {used} mm of width at this depth")

    x = -used / 2
    positions = []
    for key, (w, d, yaw) in zip(ids, boxes):
        positions.append(dict(id=key, yawDegrees=yaw, centerXMm=float(x + w / 2),
                              widthMm=float(w), depthMm=float(d)))
        x += w + gap
    result.update(usedWidthMm=float(used), endMarginMm=float((width - used) / 2),
                  row=positions)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ids", nargs="+")
    parser.add_argument("--width", type=float, required=True, help="Usable surface width in mm")
    parser.add_argument("--height", type=float, help="Usable height above the surface in mm")
    parser.add_argument("--depth", type=float, required=True, help="Usable surface depth in mm")
    parser.add_argument("--gap", type=float, default=0, help="Gap between neighbours in mm")
    parser.add_argument("--manifest", type=Path, help="Saved Horrd models.json")
    args = parser.parse_args()
    try:
        with (args.manifest.open("rb") if args.manifest else urlopen(CATALOG, timeout=30)) as stream:
            print(json.dumps(layout(json.load(stream), args.ids, args.width, args.depth, args.gap, args.height), indent=2))
    except (ValueError, KeyError, TypeError, OSError) as exc:
        parser.error(str(exc))
