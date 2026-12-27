import io
import json
import struct
import unittest

from glb_lights import inspect_glb


def fixture():
    key = "KHR_lights_punctual"
    return {
        "scene": 1,
        "scenes": [{"nodes": []}, {"nodes": [0]}],
        "nodes": [{"children": [1, 2]}] + [
            {"extensions": {key: {"light": i}}} for i in (0, 0, 1)
        ],
        "extensions": {key: {"lights": [{"type": "spot"}, {"type": "point"}]}},
    }


def binary(doc):
    chunk = json.dumps(doc).encode()
    chunk += b" " * (-len(chunk) % 4)
    return io.BytesIO(struct.pack("<4sIII4s", b"glTF", 2, len(chunk)+20, len(chunk), b"JSON") + chunk)


class LightsTest(unittest.TestCase):
    def test_instances_and_orphan(self):
        self.assertEqual(inspect_glb(binary(fixture())), {"spot": 2})
        self.assertEqual(inspect_glb(binary(fixture()), 0), {})

    def test_default_and_emission(self):
        self.assertEqual(inspect_glb(binary({"scenes": [{}], "materials": [
            {"emissiveFactor": [1, 1, 1]}]})), {})

    def test_invalid_children(self):
        for child in (0, -1, 4, True):
            doc = fixture()
            doc["nodes"][0]["children"] = [child]
            with self.assertRaises(ValueError):
                inspect_glb(binary(doc))

    def test_truncated(self):
        with self.assertRaises(ValueError):
            inspect_glb(io.BytesIO(binary(fixture()).getvalue()[:-1]))
