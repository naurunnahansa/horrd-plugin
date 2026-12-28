"""Build the shared scene budget table with a local copy of Horrd models.json."""
import csv
import json
import re
import sys
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
GROUPS = [
    ("shot-planner", "Nagi Mart"),
    ("storefront", "Storefront"),
    ("chair-rows", "Seating"),
    ("lighting", "Lighting"),
    ("", "Dental clinic"),
    ("triangle-budget", "Triangle comparison"),
]


def build(catalog):
    if catalog["revision"] != json.loads((DOCS/"nagi.json").read_text())["revision"]:
        raise ValueError("Refresh the geometry audit and Nagi Mart snapshot together")
    models = {m["page"]: m for m in catalog["models"]}
    with (ROOT/"examples/reused-meshes.csv").open() as f:
        costs = {r["page"]: r for r in csv.DictReader(f)}
    groups = {}
    for folder, key in GROUPS:
        page = (DOCS/folder/"index.html").read_text()
        links = set(re.findall(r'href="(https://horrd.com/asset/[a-z0-9_-]+)"', page))
        if not links:
            raise ValueError(folder)
        for url in sorted(links):
            groups.setdefault(url, []).append(key)
    rows = []
    for url, labels in groups.items():
        m = models[url]
        if m["license"] != "CC0-1.0" or m["page"] != "https://horrd.com/asset/" + m["id"]:
            raise ValueError(url)
        t = m["triangles"]
        if url in costs:
            row = costs[url]
            if row["sha256"] != m["glb"]["sha256"] or int(row["stored_triangles"]) != t:
                raise ValueError(url)
            t = int(row["scene_triangles"])
        b = m["glb"]["bytes"]
        n = escape(m["name"])
        rows.append(f'<tr data-bytes="{b}" data-tri="{t}"><th scope="row"><a href="{url}">{n}</a>'
                    f'<small>{" · ".join(labels)}</small></th><td>{b:,}</td><td>{t:,}</td>'
                    f'<td><input type="number" required min="0" max="999" value="0" aria-label="{n} copies"></td></tr>')
    output = DOCS / "scene-budget/index.html"
    start, rest = output.read_text().split("<!--models-->")
    _, end = rest.split("<!--end-->")
    start = re.sub(r'\d+ CC0 models', f'{len(rows)} CC0 models', start)
    output.write_text(start+"<!--models-->\n"+"\n".join(rows)+"\n<!--end-->"+end)
    print(len(rows), "distinct models")


if __name__ == "__main__":
    build(json.loads(Path(sys.argv[1]).read_text()))
