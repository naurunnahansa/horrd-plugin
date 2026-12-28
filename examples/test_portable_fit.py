import runpy
import unittest
from pathlib import Path

script = Path(__file__).resolve().parents[1] / "skills/horrd-model-fit/scripts/fit.py"
shortlist = runpy.run_path(str(script))["shortlist"]


def item(key, size):
    return dict(name="Glass coffee table", license="CC0-1.0", id=key,
                page="https://horrd.com/asset/" + key,
                measurementsMm=dict(width=1200, depth=600, height=420),
                glb=dict(bytes=size), triangles=100)


class FitTest(unittest.TestCase):
    def setUp(self):
        self.data = dict(revision="test", models=[item("a", 200), item("b", 150)])

    def test_inclusive(self):
        limits = dict(width=1200, depth=600, height=420, triangles=100, bytes=150)
        self.assertEqual(shortlist(self.data, "TABLE glass", limits)["fits"], 1)
        for key in limits:
            self.assertEqual(shortlist(self.data, "table", {key: limits[key]-1})["fits"], 0)

    def test_sort_and_limit(self):
        result = shortlist(self.data, "coffee", {}, 1)
        self.assertEqual(result["fits"], 2)
        self.assertEqual([m["glbBytes"] for m in result["results"]], [150])

    def test_rights_and_empty(self):
        self.data["models"][0]["license"] = "CC-BY"
        self.assertEqual(shortlist(self.data, "table", {})["nameMatchesCC0"], 1)
        self.assertEqual(shortlist(self.data, "sofa", {})["nameMatchesCC0"], 0)

    def test_invalid(self):
        for value in (0, -1, float("nan"), float("inf")):
            with self.assertRaises(ValueError):
                shortlist(self.data, "table", {"depth": value})
        self.data["models"][0]["page"] = "https://example.org/"
        with self.assertRaises(ValueError):
            shortlist(self.data, "table", {})


if __name__ == "__main__":
    unittest.main()
