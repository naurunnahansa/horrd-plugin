import json
from urllib.parse import quote, urlencode
from urllib.request import Request, urlopen

api = "https://horrd.com/v1/assets"


def get(url):
    request = Request(url, headers={"User-Agent": "Horrd-Examples/1.0", "Accept": "application/json"})
    with urlopen(request, timeout=15) as response:
        return json.load(response)


query = urlencode(dict(q="shop lightbox", provider="horrd",
                       kind="Model", limit=5))
items = get(api + "?" + query)["items"]
hit = next((x for x in items if x["license"] == "CC0-1.0"
            and "GLB" in x["files"]), None)
if not hit:
    raise ValueError("No CC0 GLB on this page")

model = get(api + "/" + quote(hit["id"], safe=""))
glb = model["files"].get("GLB", {})
size = glb.get("bytes")
if (model["id"] != hit["id"] or model["license"] != "CC0-1.0"
        or model["provider"] != "horrd" or type(size) is not int
        or not 1 <= size <= 2_000_000):
    raise ValueError("Check the model, license or size limit")
print(model["page"], size, glb["url"])
