// Build a listing from the bulk index, then resolve one selected asset.
// Neither step transfers a model or an archive.
const base = 'https://horrd.com/assets/'

function requireCC0(item) {
  if (item?.license !== 'CC0-1.0' || !/^[a-z0-9_-]+$/i.test(item.id || '')) {
    throw new Error('Expected a CC0 asset with a valid ID')
  }
}

function link(path) {
  if (!path) return null
  const url = new URL(path, base)
  return url.protocol === 'https:' && !url.username && !url.password ? url.href : null
}

export function catalogCard(item) {
  requireCC0(item)
  return {
    id: item.id,
    page: 'https://horrd.com/asset/' + item.id,
    preview: link(item.files?.Preview?.path),
    glb: link(item.files?.GLB?.path)
  }
}

export async function fileOptions(id, request = fetch) {
  if (!/^[a-z0-9_-]+$/i.test(id || '')) throw new Error('Invalid asset ID')
  const response = await request('https://horrd.com/v1/assets/' + id, {credentials: 'omit'})
  if (!response.ok) throw new Error('Asset metadata HTTP ' + response.status)
  const item = await response.json()
  requireCC0(item)
  if (item.id !== id) throw new Error('Unexpected asset ID')
  const options = []
  for (const [format, file] of Object.entries(item.files || {})) {
    if (!/^(GLB|Source ZIP|[1-9][0-9]*K ZIP)$/.test(format)) continue
    const url = link(file?.url)
    if (!url || new URL(url).origin !== 'https://horrd.com') continue
    options.push({format, url, bytes: file.bytes ?? null, sourceBytes: file.sourceBytes ?? null})
  }
  return options
}
