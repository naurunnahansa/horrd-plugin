"""Offline checks for public examples and copyable code."""
from io import BytesIO
from pathlib import Path
import unittest
from unittest.mock import patch

import museum_scans


class CatalogExamples(unittest.TestCase):
    def test_copyable_examples_match_files(self):
        folder = Path(__file__).parent
        guide = (folder / "check-glb.md").read_text(encoding="utf-8")
        for language, extension in (("python", "py"), ("js", "mjs")):
            with self.subTest(language=language):
                snippet = guide.split("```" + language + "\n", 1)[1].split("```", 1)[0]
                self.assertEqual(snippet, (folder / ("check-glb." + extension)).read_text(encoding="utf-8"))

    def test_museum_client_identifies_itself_and_opts_out(self):
        with patch.object(museum_scans, "urlopen", return_value=BytesIO(b"{}")) as open_url:
            self.assertEqual(museum_scans.fetch(museum_scans.API), {})
        request = open_url.call_args.args[0]
        self.assertEqual(request.get_header("User-agent"), "Horrd-Examples/1.0")
        self.assertEqual(request.get_header("Accept"), "application/json")
        self.assertEqual(request.get_header("X-horrd-analytics"), "off")
