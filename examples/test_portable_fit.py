import json
import runpy
import unittest
from pathlib import Path

script = Path(__file__).resolve().parents[1] / "skills/horrd-model-fit/scripts/fit.py"
module = runpy.run_path(str(script))
shortlist = module["shortlist"]
complete_export = module["complete_export"]


def item(key, size):
    return dict(name="Glass coffee table", license="CC0-1.0", id=key,
                page="https://horrd.com/asset/" + key,
                measurementsMm=dict(width=1200, depth=600, height=420),
                glb=dict(bytes=size), triangles=100)


class FitTest(unittest.TestCase):
    def setUp(self):
        self.data = dict(revision="test", models=[item("a", 200), item("b", 150)])

    def test_public_export_gap(self):
        atlas = json.loads((script.parents[1] / "references/atlas.json").read_bytes())
        self.assertEqual(complete_export(self.data), (self.data, 0))
        data = dict(self.data, revision=atlas["revision"])
        full, added = complete_export(data)
        self.assertEqual(added, 26)
        self.assertEqual(len(data["models"]), 2)
        self.assertEqual(complete_export(full), (full, 0))
        self.assertEqual(shortlist(full, "coffee urn", {"width": 354.2})["fits"], 1)
        self.assertEqual(shortlist(full, "coffee urn", {"width": 354})["fits"], 0)
        self.assertEqual(complete_export(dict(data, models=[]))[1], 0)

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

    def test_single_limit_only(self):
        fits = shortlist(self.data, "table", {"bytes": 150})
        self.assertNotIn("singleLimitAlternatives", fits)
        self.assertNotIn("singleLimitAlternatives", shortlist(self.data, "sofa", {"bytes": 140}))
        both = shortlist(self.data, "table", {"bytes": 140, "width": 1100})
        self.assertNotIn("singleLimitAlternatives", both)
        self.data["models"][0]["measurementsMm"]["width"] = 1100
        self.data["models"].append(dict(item("c", 1), license="CC-BY"))
        result = shortlist(self.data, "table", {"bytes": 150, "width": 1100})
        self.assertEqual(result["fits"], 0)
        self.assertEqual(result["results"], [])
        sizes = [(r["constraint"], r["minimum"], r["unit"]) for r in result["singleLimitAlternatives"]]
        self.assertEqual(sizes, [("bytes", 200, "bytes"), ("width", 1200, "mm")])

    def test_smallest_relaxation(self):
        alt = shortlist(self.data, "table", {"bytes": 120})["singleLimitAlternatives"]
        self.assertEqual(len(alt), 1)
        self.assertEqual(alt[0]["page"], "https://horrd.com/asset/b")
        self.assertEqual(alt[0]["minimum"], 150)


if __name__ == "__main__":
    unittest.main()
