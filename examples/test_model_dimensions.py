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
