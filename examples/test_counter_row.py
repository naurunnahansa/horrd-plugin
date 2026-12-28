from itertools import product
import unittest
from counter_row import layout, millimetres


def catalog():
    return dict(revision="test", models=[dict(
        id=name, page=name, license="CC0-1.0", triangles=10,
        glb=dict(bytes=20, sha256="b" * 64),
        measurementsMm=dict(width=w, depth=d, height=78))
        for name, w, d in [("stick", 82, 372), ("bowl", 235, 211), ("box", 280, 160)]])


class TestCounter(unittest.TestCase):
    def test_example(self):
        plan = layout(catalog(), ["stick", "bowl"], 650, 300, 30)
        self.assertEqual(plan["endMarginMm"], 6.5)
        self.assertEqual([p["centerXMm"] for p in plan["row"]], [-132.5, 201])
        self.assertEqual([p["yawDegrees"] for p in plan["row"]], [90, 0])

    def test_exact_fit_and_reuse(self):
        result = layout(catalog(), ["stick", "stick"], 164.1, 372, 0.1)
        self.assertEqual(result["endMarginMm"], 0)
        self.assertEqual(result["uniqueGlbBytes"], 20)
        self.assertEqual(result["placedCatalogTriangles"], 20)

    def test_minimal_turns_against_all_orientations(self):
        data = catalog()
        ids = [item["id"] for item in data["models"]]
        for width, depth in product([453, 597, 758, 803, 947], [160, 211, 235, 280, 372]):
            possible = []
            for turns in product([0, 1], repeat=3):
                sizes = [(w, d)[::1-2*t] for (w, d), t in zip(
                    [(82, 372), (235, 211), (280, 160)], turns)]
                if sum(w for w, _ in sizes) + 60 <= width and max(d for _, d in sizes) <= depth:
                    possible.append(sum(turns))
            if not possible:
                with self.assertRaises(ValueError):
                    layout(data, ids, width, depth, 30)
            else:
                plan = layout(data, ids, width, depth, 30)
                self.assertEqual(sum(p["yawDegrees"] for p in plan["row"]), 90 * min(possible))

    def test_reject_invalid_inputs(self):
        for args in [(0, 400, 0), (300, 500, -1), (float("nan"), 500, 0)]:
            with self.assertRaises(ValueError):
                layout(catalog(), ["stick"], *args)
        with self.assertRaises(ValueError):
            layout(catalog(), [], 500, 400)

    def test_optional_height_after_turn(self):
        data = catalog()
        data["models"][0]["measurementsMm"]["height"] = 78.2
        no_limit = layout(data, ["stick", "bowl"], 650, 300, 30)
        self.assertNotIn("overheadMm", no_limit)
        for height, expected in [(78.2, 0), (80, 1.8)]:
            plan = layout(data, ["stick", "bowl"], 650, 300, 30, height)
            self.assertEqual(plan["overheadMm"], expected)
            self.assertEqual(plan["usedHeightMm"], 78.2)
            self.assertEqual(plan["row"], no_limit["row"])
        with self.assertRaisesRegex(ValueError, "stick needs 78.2 mm of height .*short by 0.1 mm"):
            layout(data, ["bowl", "stick"], 650, 300, 30, 78.1)

    def test_invalid_height(self):
        for limit in [0, -1, float("nan"), float("inf")]:
            with self.assertRaisesRegex(ValueError, "positive usable height"):
                layout(catalog(), ["stick"], 650, 300, height=limit)

    def test_cli_width_keeps_decimal_boundary(self):
        import argparse
        for text in ("NaN", "inf", "oops", "1e999"):
            with self.assertRaises(argparse.ArgumentTypeError):
                millimetres(text)
        ids = ["bowl", "box"]
        plan = layout(catalog(), ids, millimetres("515"), 300)
        self.assertEqual([r["yawDegrees"] for r in plan["row"]], [0, 0])
        plan = layout(catalog(), ids, millimetres("514.99999999999999"), 300)
        self.assertEqual([r["yawDegrees"] for r in plan["row"]], [0, 90])
