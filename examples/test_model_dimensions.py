import unittest
from model_dimensions import dimensions


def fixture():
    return dict(revision="example", models=[dict(
        id="chair", license="CC0-1.0", page="example",
        measurementsMm=dict(height=750, width=430, depth=510),
        glb={"sha256": "a" * 64})])


class TestDimensions(unittest.TestCase):
    def test_named_axes_and_repeated_ids(self):
        result = dimensions(fixture(), ["chair", "chair"])
        self.assertEqual(len(result["models"]), 2)
        self.assertEqual(result["models"][0]["yUpSizeM"], [0.43, 0.75, 0.51])
        self.assertEqual(result["models"][0]["depthM"], 0.51)

    def test_unknown_and_duplicate_catalog_ids(self):
        data = fixture()
        with self.assertRaises(ValueError):
            dimensions(data, ["missing"])
        data["models"] *= 2
        with self.assertRaises(ValueError):
            dimensions(data, ["chair"])

    def test_invalid_measurement_and_license(self):
        for bad in (True, 0, -10, float("nan"), float("inf")):
            data = fixture()
            data["models"][0]["measurementsMm"]["depth"] = bad
            with self.assertRaises(ValueError):
                dimensions(data, ["chair"])
        data = fixture()
        data["models"][0]["license"] = "other"
        with self.assertRaises(ValueError):
            dimensions(data, ["chair"])


class ScenePlanTests(unittest.TestCase):
    def test_repeat_and_sheet_order(self):
        from model_dimensions import scene_plan
        data = fixture()
        row = data["models"][0]
        row.update(triangles=30)
        row["glb"]["bytes"] = 50
        keys = [f"prop-{i}" for i in range(13)]
        data["models"] = [dict(row, id=k) for k in reversed(keys)]
        out = scene_plan(data, keys + [keys[0]])
        self.assertEqual(out["placements"], 14)
        self.assertEqual(out["uniqueGlbBytes"], 650)
        self.assertEqual(out["placedCatalogTriangles"], 420)
        self.assertEqual(out["models"][0]["copies"], 2)
        self.assertEqual([s.split("ids=")[1].split(",") for s in out["contactSheets"]],
                         [keys[:12], keys[12:]])

    def test_invalid_inputs(self):
        from model_dimensions import scene_plan
        data = fixture()
        for keys in ([], ["unknown"], ["chair,other"], ["chair?x"]):
            with self.assertRaises(ValueError):
                scene_plan(data, keys)
        data["models"][0]["glb"]["bytes"] = 100
        for n in (0, -1, True, 1.5):
            data["models"][0]["triangles"] = n
            with self.assertRaises(ValueError):
                scene_plan(data, ["chair"])
