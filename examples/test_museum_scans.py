import unittest
from urllib.parse import parse_qs, urlsplit
from museum_scans import select


def fixture(change_revision=False, repeat=False):
    def get(url):
        query = parse_qs(urlsplit(url).query)
        if query:
            offset = int(query["offset"][0])
            if offset and query.get("revision") != ["v1"]:
                raise AssertionError("Second page must pin the first revision")
            return {"revision": "v2" if offset and change_revision else "v1",
                    "total": 4, "offset": offset, "nextOffset": None if offset else 2,
                    "items": [{"id": "other-smithsonian-" + k}
                              for k in (("c", "a" if repeat else "d") if offset else ("a", "b"))]}
        key = url.split("/")[-1]
        return {"id": key, "kind": "Model", "provider": "other", "title": key,
                "source": "Somebody else" if key.endswith("b") else "Smithsonian Institution",
                "license": "CC-BY" if key.endswith("c") else "CC0-1.0",
                "original": "https://sketchfab.com/3d-models/" + key, "page": "https://horrd.com/asset/" + key,
                "files": {"GLB": {"bytes": 100 if key.endswith("a") else 90, "sha256": "0" * 64}}}
    return get


class MuseumSearch(unittest.TestCase):
    def test_only_last_page_qualifies(self):
        result = select(100, fixture())
        self.assertEqual(result["examined"], 4)
        self.assertEqual([m["id"] for m in result["matches"]], ["other-smithsonian-d"])

    def test_source_credit_is_independent_of_id_prefix(self):
        original = fixture()
        key = "other-si-0c3fcd777157"

        def get(url):
            row = original(url)
            if "items" in row and row["offset"] == 0:
                row["items"][0]["id"] = key
            elif row.get("id") == key:
                row["source"] = "The Smithsonian Institution"
            return row

        self.assertEqual([r["id"] for r in select(100, get)["matches"]],
                         [key, "other-smithsonian-d"])

    def test_reject_inconsistent_pages(self):
        for get in (fixture(change_revision=True), fixture(repeat=True)):
            with self.assertRaises(ValueError):
                select(100, get)


if __name__ == "__main__":
    unittest.main()
