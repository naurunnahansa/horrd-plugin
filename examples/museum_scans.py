"""List CC0 Smithsonian scans below a GLB size limit. Fetch metadata only."""
import argparse
import json
import re
from urllib.parse import urlencode
from urllib.request import Request, urlopen

API = "https://horrd.com/v1/assets"


def fetch(url):
    request = Request(url, headers={
        "User-Agent": "Horrd-Examples/1.0",
        "Accept": "application/json",
        "X-Horrd-Analytics": "off",
    })
    with urlopen(request, timeout=25) as response:
        return json.load(response)


def select(max_bytes, get=fetch):
    params = {"q": "Smithsonian", "kind": "Model", "provider": "other", "limit": 10, "offset": 0}
    ids = []
    while True:
        page = get(API + "?" + urlencode(params))
        if not page["revision"] or params.setdefault("revision", page["revision"]) != page["revision"]:
            raise ValueError("Catalog changed. Restart the search.")
        if page["offset"] != len(ids):
            raise ValueError("Unexpected page offset")
        ids.extend(item["id"] for item in page["items"])
        offset = page["nextOffset"]
        if offset is None:
            break
        if offset != len(ids) or offset <= params["offset"]:
            raise ValueError("Unexpected next offset")
        params["offset"] = offset
    if len(set(ids)) != len(ids) or len(ids) != page["total"]:
        raise ValueError("Incomplete search or duplicate IDs")

    matches = []
    for key in ids:
        if not re.fullmatch(r"other-[a-z0-9][a-z0-9_-]{0,56}", key):
            continue
        asset = get(API + "/" + key)
        if (asset["id"] != key or asset["provider"] != "other" or asset["kind"] != "Model"
                or asset["license"] != "CC0-1.0"
                or asset["source"] not in {"Smithsonian Institution", "The Smithsonian Institution"}
                or not asset["original"].startswith("https://sketchfab.com/3d-models/")):
            continue
        glb = asset["files"].get("GLB")
        if glb and 0 < glb["bytes"] < max_bytes:
            matches.append({"id": key, "title": asset["title"], "bytes": glb["bytes"],
                            "sha256": glb["sha256"], "page": asset["page"], "original": asset["original"]})
    return {"search_revision": params["revision"], "examined": len(ids),
            "matches": sorted(matches, key=lambda row: (row["bytes"], row["id"]))}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--under", type=int, default=6_000_000, help="Exclusive byte limit")
    print(json.dumps(select(parser.parse_args().under), indent=2, ensure_ascii=False))
