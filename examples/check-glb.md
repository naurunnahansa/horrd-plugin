# Check a free CC0 model before downloading a GLB

Find a shop lightbox for a storefront scene. Search the first five results for a CC0 model with a GLB, then check the selected file against a 2 MB limit. Both examples make two metadata requests on success and print the listing, byte count and file URL. Neither downloads the model.

[Shop lightbox](https://horrd.com/asset/universal-city-h422-shop-lightbox-cc0) · [Horrd REST API](https://horrd.com/developers/#http) · [OpenAPI description](https://horrd.com/openapi.json)

## JavaScript

Run the [module](check-glb.mjs) with `node examples/check-glb.mjs` in Node.js 20 or later. You can also use it in a browser module.

```js
const api = "https://horrd.com/v1/assets"
async function get(url) {
  const response = await fetch(url, {credentials: "omit"})
  if (!response.ok) throw Error("HTTP " + response.status)
  return response.json()
}

const query = new URLSearchParams({
  q: "shop lightbox", provider: "horrd", kind: "Model", limit: "5"
})
const {items} = await get(api + "?" + query)
const hit = items.find(x =>
  x.license === "CC0-1.0" && x.files.includes("GLB")
)
if (!hit) throw Error("No CC0 GLB on this page")

const model = await get(api + "/" + encodeURIComponent(hit.id))
const glb = model.files?.GLB
if (model.id !== hit.id || model.license !== "CC0-1.0" ||
    model.provider !== "horrd" || !Number.isSafeInteger(glb?.bytes) ||
    glb.bytes < 1 || glb.bytes > 2_000_000) {
  throw Error("Check the model, license or size limit")
}
console.log(model.page, glb.bytes, glb.url)
```

## Python

Run the [standard library example](check-glb.py) with `python3 examples/check-glb.py`.

```python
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
```

The shop lightbox used 1,819,904 bytes when checked on December 28, 2026. That leaves 180,096 bytes in the budget. If your first match exceeds the limit, check another result or narrow the query.

For a different prop, edit `q`. The search response lists file labels. The detail response maps labels to records, including the byte size and SHA-256 digest. To check more than five matches, follow `nextOffset` until it is null and restart if the catalog revision changes. [Compare file sizes and triangle costs](https://naurunnahansa.github.io/horrd-plugin/triangle-budget/) before planning repeated props.
