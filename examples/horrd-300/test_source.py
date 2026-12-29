"""Run with python3 -B test_source.py beside find_source.py."""
import contextlib
import io
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import find_source as finder


class SourceTests(unittest.TestCase):
    def run_cli(self, *paths):
        text = io.StringIO()
        with contextlib.redirect_stdout(text):
            status = finder.main(["--json", *map(str, paths)])
        return status, json.loads(text.getvalue())

    def test_four_volumes_and_three_hundred_models(self):
        edition = json.loads(finder.MANIFEST.read_text(encoding="utf-8"))
        index = finder.build_index(edition)
        self.assertEqual([len(v["models"]) for v in edition["volumes"]], [55, 80, 85, 80])
        self.assertEqual(len(index), 304)
        key = (1058100, "6bd0b13f9c813b729f8ba75ee14a042ddcf82d4e1ba2917c7f7cdb4bec47e8f5")
        self.assertEqual(index[key]["name"], "Three-button keypad")
        self.assertEqual(index[key]["url"], "https://horrd.com/asset/universal-home-223-collection2-cc0")

    def test_renamed_and_modified_copy(self):
        from hashlib import sha256
        with tempfile.TemporaryDirectory() as temp:
            f = Path(temp) / "renamed.glb"
            f.write_bytes(b"tiny sample")
            collection = {(11, sha256(b"tiny sample").hexdigest()): {"status": "exact_model"}}
            self.assertEqual(finder.inspect(f, collection, {11})["status"], "exact_model")
            f.write_bytes(b"tiny Sample")
            self.assertEqual(finder.inspect(f, collection, {11})["status"], "unmatched")

    def test_unknown_missing_directory(self):
        with tempfile.TemporaryDirectory() as temp:
            f = Path(temp) / "unknown.glb"
            f.write_bytes(b"unrelated")
            self.assertEqual(self.run_cli(f)[0], 1)
            code, results = self.run_cli(f, Path(temp) / "missing", temp)
            self.assertEqual(code, 2)
            self.assertEqual([r["status"] for r in results], ["unmatched", "error", "error"])

    def test_changed_manifest(self):
        with patch.object(finder, "MANIFEST", Path(__file__)):
            with self.assertRaises(SystemExit) as cm, contextlib.redirect_stderr(io.StringIO()):
                finder.main(["--json", "x.glb"])
            self.assertEqual(cm.exception.code, 2)


if __name__ == "__main__":
    unittest.main()
