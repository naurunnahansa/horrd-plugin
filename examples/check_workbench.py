"""Check the specific workshop collider file and straight paths through it. Python 3.9+."""
from pathlib import Path
import re

def vector(s):
    x, y, z = map(float, s.split(","))
    return tuple(round(n*1000, 5) for n in (x, y, z))


def boxes():
    scene = Path(__file__).with_name("workbench-collision.tscn").read_text()
    sizes = dict(re.findall(r'type="BoxShape3D" id="(\w+)"\]\nsize = Vector3\(([^)]+)\)', scene))
    nodes = re.findall(r'name="(\w+)" type="CollisionShape3D" parent="\."\]\nposition = Vector3\(([^)]+)\)\nshape = SubResource\("(\w+)"\)', scene)
    if len(sizes) != 9 or len(nodes) != 9 or 'type="StaticBody3D"' not in scene:
        raise ValueError("Expected nine boxes under one static body")
    for name, center, ref in nodes:
        axes = tuple((c - s/2, c + s/2) for c, s in zip(vector(center), vector(sizes[ref])))
        yield name, axes


def blockers(x, bottom, width, height):
    """Sweep the full Z axis at fixed X and Y in mm. Count contact as blocked."""
    if min(width, height) <= 0:
        raise ValueError("Use positive dimensions")
    result = []
    for name, ((left, right), (low, high), _) in boxes():
        if x + width/2 >= left and x - width/2 <= right and bottom + height >= low and bottom <= high:
            result.append(name)
    return result


if __name__ == "__main__":
    for x, bottom, height, expected in [
        (0, 10, 180, []), (0, 10, 220, ["Shelf"]),
        (0, 310, 250, []), (0, 310, 300, ["UpperRails"]),
        (627, 10, 180, ["RightRear", "RightFront"]),
    ]:
        actual = blockers(x, bottom, 180, height)
        if actual != expected:
            raise ValueError((expected, actual))
        print(x, bottom, height, ", ".join(actual) or "clear")
