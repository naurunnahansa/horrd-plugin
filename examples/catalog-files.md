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

## Find free GLB models under 2 MB with curl and jq

Start with the [small GLB collection](https://horrd.com/models/small-glb/) for measured models. For a strict transfer limit, you can also filter the full catalog by file size. This includes new releases before they appear in the measured collection. The command prints the GLB byte count, title and link to each model's download options. It fetches metadata only.

```sh
curl -fsSL https://horrd.com/assets/catalog.json |
  jq -er '[.items[] | select(.provider == "horrd" and .kind == "Model"
    and .license == "CC0-1.0"
    and (.files.GLB.bytes | type == "number" and . > 0 and . < 2000000))]
    | sort_by(.files.GLB.bytes, .id)[]
    | [.files.GLB.bytes, .title, ("https://horrd.com/asset/" + .id)] | @tsv'
```

For example, two AI-assisted Atlas props fit individually.

| Model and download options | GLB bytes | Source ZIP bytes |
|---|---:|---:|
| [Seat cover dispenser](https://horrd.com/asset/horrd-atlas-c0026-toilet-seat-cover-dispenser-cc0) | 1,965,372 | 3,593,436 |
| [Door push bar](https://horrd.com/asset/horrd-atlas-c0029-push-bar-exit-device-cc0) | 1,972,504 | 3,311,219 |

Together the GLBs use 3,937,876 bytes. That leaves 62,124 bytes in a 4 MB scene budget if each file is loaded once. On each model page, choose **GLB** for the scene or **Source ZIP** for the project files. The archive sizes are separate.
