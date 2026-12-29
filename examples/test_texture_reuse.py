"""Run with python3 -m unittest discover -s examples -p test_texture_reuse.py."""

from hashlib import sha256
import json
from pathlib import Path
from struct import pack
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch
from zipfile import ZipFile, ZIP_DEFLATED

import texture_reuse as reuse


def make_glb(data=b"ABCD", ranges=((0, 4),), name="first", override=None):
    # Small stand-ins for encoded image bytes. The audit does not decode images.
    doc = {"asset": {"version": "2.0", "generator": name}}
    if data:
        doc["buffers"] = [{"byteLength": len(data)}]
        doc["bufferViews"] = [{"buffer": 0, "byteOffset": offset, "byteLength": size}
                              for offset, size in ranges]
        doc["images"] = [{"bufferView": i, "mimeType": "image/png"} for i in range(len(ranges))]
    doc.update(override or {})
    body = json.dumps(doc).encode()
    body += b" " * (-len(body) % 4)
    chunks = pack("<I4s", len(body), b"JSON") + body
    if data:
        padded = data + b"\0" * (-len(data) % 4)
        chunks += pack("<I4s", len(padded), b"BIN\0") + padded
    return pack("<4sII", b"glTF", 2, 12 + len(chunks)) + chunks


class ReuseTests(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.folder = Path(temp.name)

    def model(self, name, *args, **kwargs):
        path = self.folder / (name + ".glb")
        path.write_bytes(make_glb(*args, name=name, **kwargs))
        return path

    def test_three_files_share_one_image(self):
        models = [self.model(name) for name in ("a", "b", "c")]
        result = reuse.audit(models, groups=True)
        self.assertEqual(result["repeated_across_glbs_bytes"], 8)
        self.assertEqual(result["embedded_image_bytes"], 12)
        self.assertEqual(result["groups"], [{
            "sha256": sha256(b"ABCD").hexdigest(), "image_bytes": 4, "repeated_bytes": 8,
            "glbs": ["1/a.glb", "2/b.glb", "3/c.glb"],
        }])
        self.assertEqual(result["glb_bytes"], sum(p.stat().st_size for p in models))

    def test_identical_glbs_count_only_once(self):
        original = self.model("a")
        other = self.folder / "renamed.GLB"
        other.write_bytes(original.read_bytes())
        result = reuse.audit([original, original, other])
        self.assertEqual(result["skipped_identical_glbs"], 2)
        self.assertEqual(result["distinct_glbs"], 1)
        self.assertEqual(result["glb_bytes"], original.stat().st_size)
        self.assertEqual(result["repeated_across_glbs_bytes"], 0)

    def test_range_aliases_and_extra_physical_copies(self):
        a = self.model("a", b"ABCDABCD", ((0, 4), (0, 4), (4, 4)))
        b = self.model("b")
        result = reuse.audit([a, b])
        self.assertEqual(result["embedded_image_bytes"], 12)
        self.assertEqual(result["repeated_within_glb_bytes"], 4)
        self.assertEqual(result["repeated_across_glbs_bytes"], 4)

    def test_different_bytes_and_empty_file(self):
        result = reuse.audit([self.model("a"), self.model("b", b"ABCE"), self.model("c", b"")])
        self.assertEqual(result["distinct_glbs"], 3)
        self.assertEqual(result["distinct_images"], 2)
        self.assertEqual(result["repeated_across_glbs_bytes"], 0)
        self.assertNotIn("groups", result)

    def test_folder_and_zip_do_not_extract_or_double_count(self):
        self.model("a")
        folder = self.folder / "nested"
        folder.mkdir()
        (folder / "b.GLB").write_bytes(make_glb(name="b"))
        archive = self.folder / "pack.zip"
        with ZipFile(archive, "w", ZIP_DEFLATED) as z:
            z.writestr("c.glb", make_glb(name="c"))
            z.writestr("other/a.glb", make_glb(name="a"))
            z.writestr("notes.txt", "ignore")
        result = reuse.audit([self.folder, archive])
        self.assertEqual(result["distinct_glbs"], 3)
        self.assertEqual(result["skipped_identical_glbs"], 1)
        self.assertEqual(result["repeated_across_glbs_bytes"], 8)
        self.assertFalse((self.folder / "c.glb").exists())

    def test_reject_uri_and_malformed_views(self):
        for doc in ({"images": [{"uri": "file.png"}]}, {"images": [{"uri": "data:,abcd"}]},
                    {"images": [{"bufferView": -1}]},
                    {"images": [{"bufferView": True}]}, {"images": [{"bufferView": 1}]},
                    {"bufferViews": [{"buffer": 1, "byteLength": 4}]},
                    {"buffers": [{"byteLength": 4, "uri": "file.bin"}]}):
            with self.subTest(doc=doc), self.assertRaises(ValueError):
                reuse.payloads(make_glb(override=doc))

    def test_bounds_padding_and_overlap(self):
        self.assertEqual(len(reuse.payloads(make_glb(b"ABC", ((0, 3),)))), 1)
        for raw in (b"", make_glb()[:-1], b"bad!" + make_glb()[4:],
                    make_glb(b"ABC", ((0, 4),)), make_glb(ranges=((0, 3), (2, 2))),
                    make_glb(ranges=((-1, 3),)), make_glb(ranges=((1, 0),))):
            with self.subTest(length=len(raw)), self.assertRaises(ValueError):
                reuse.payloads(raw)

    def test_limits_and_empty_input(self):
        with self.assertRaisesRegex(ValueError, "no GLB"):
            reuse.audit([self.folder])
        models = [self.model("a"), self.model("b")]
        for option, limit in (("MAX_FILE", 50), ("MAX_JSON", 4), ("MAX_ENTRIES", 1),
                              ("MAX_TOTAL", models[0].stat().st_size)):
            with self.subTest(option=option), patch.object(reuse, option, limit):
                with self.assertRaises(ValueError):
                    reuse.audit(models)


if __name__ == "__main__":
    unittest.main()
