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
