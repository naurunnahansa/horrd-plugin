# Show GLB downloads and PBR texture ZIPs in a 3D asset browser

A preview-only record in the [bulk catalog](https://horrd.com/assets/catalog.json) can still have downloadable files. For example, [Wood 001](https://horrd.com/asset/acg-wood001) has a remote thumbnail in the index. Its [detail response](https://horrd.com/v1/assets/acg-wood001) lists 1K, 2K and 4K texture ZIPs. The [folding chair](https://horrd.com/asset/universal-home-502-collection16-cc0) has a GLB and editable source.

Use [catalog-files.mjs](catalog-files.mjs) in a browser module or run the example below from the repository root with Node.js 20 or later. It requests metadata only.

```sh
node --input-type=module <<'JS'
import {catalogCard, fileOptions} from './examples/catalog-files.mjs'

const response = await fetch('https://horrd.com/assets/catalog.json')
if (!response.ok) throw new Error('Catalog HTTP ' + response.status)
const {items, revision} = await response.json()
console.log('Catalog revision', revision)
for (const id of ['acg-wood001', 'universal-home-502-collection16-cc0']) {
  const row = items.find(item => item.id === id)
  if (!row) continue
  const card = catalogCard(row)
  console.log(card)
  console.table(await fileOptions(card.id))
}
JS
```

## What the interface should show

- **Results grid.** Cache the index once per revision. Use `card.preview` for the image and `card.page` for the listing. Resolve paths with `new URL(path, 'https://horrd.com/assets/')` so absolute HTTPS previews keep their original host.
- **Model button.** Show a GLB action only when `card.glb` exists. A model may instead offer a resolution-specific ZIP. The first file in a record may be a thumbnail.
- **Selected item.** Call `fileOptions(id)` when the user opens a result. Display one action per returned format. An empty array means this example found no supported file. Keep the listing link available. For a ZIP, `sourceBytes` describes the source payload. The final archive size can differ.
- **Transfer.** Wait for a deliberate choice before fetching a model or archive. A viewer loading a GLB also uses the [daily file allowance](https://horrd.com/v1/quota).

For a small search box, use the [paginated API](https://horrd.com/developers/#http) instead of loading the full index. Run the [offline tests](catalog-files.test.mjs) with `node --test examples/catalog-files.test.mjs`.
