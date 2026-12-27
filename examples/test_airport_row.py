import unittest
from airport_row import plan, DESK, CART, GATE


def fixture():
    return dict(revision="sample", models=[dict(
        id=key, page="https://horrd.com/asset/" + key, license="CC0-1.0",
        glb=dict(bytes=size, sha256="a"*64), triangles=triangles,
        measurementsMm=dict(width=width, height=1000, depth=depth))
        for key, width, depth, triangles, size in [
            (DESK, 1856.41, 2405.85, 37688, 3229860),
            (CART, 683.9, 998.76, 36244, 9084644),
            (GATE, 1132, 1524.7, 29568, 1331188)]])


class TestAirport(unittest.TestCase):
    def test_reference(self):
        result = plan(fixture())
        self.assertEqual([m["copies"] for m in result["models"]], [1, 2, 1])
        self.assertEqual(result["placements"], 4)
        self.assertEqual(result["uniqueGlbBytes"], 13645692)
        self.assertEqual(result["placedCatalogTriangles"], 139744)
        self.assertEqual(result["spanMm"], 4806.21)
        self.assertEqual(result["unusedWidthMm"], 193.79)
        self.assertEqual(result["depthMm"], 2405.85)
        self.assertEqual(result["centersMm"], dict(deskX=928.205,
                         firstTrolleyX=2348.36, trolleyStepX=833.9, gateX=4240.21))

    def test_width_mesh_and_file_limits(self):
        for width, tris, count in [(5640, 175988, 2), (5641, 175987, 2), (5641, 175988, 3)]:
            result = plan(fixture(), width_mm=width, triangles=tris, max_bytes=13645692)
            self.assertEqual(result["models"][1]["copies"], count)
            self.assertEqual(result["uniqueGlbBytes"], 13645692)
        for kwargs in [dict(width_mm=3972), dict(triangles=103499), dict(max_bytes=13645691),
                       dict(gap_mm=-1), dict(width_mm=True)]:
            with self.assertRaises(ValueError):
                plan(fixture(), **kwargs)

    def test_missing_duplicate_or_invalid_data(self):
        data = fixture()
        data["models"].pop()
        with self.assertRaises(ValueError):
            plan(data)
        data = fixture()
        data["models"].append(data["models"][0])
        with self.assertRaises(ValueError):
            plan(data)
        for field, value in [("page", "wrong"), ("license", "unknown"),
                             ("glb", dict(bytes=1, sha256="bad"))]:
            data = fixture()
            data["models"][1][field] = value
            with self.assertRaises(ValueError):
                plan(data)
