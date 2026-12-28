# Choose CC0 PBR textures for a Blender scene under a 28 MB source budget

A camera looks across a wooden worktop towards a brick wall. Which surface gets the higher resolution? At 2K each, these two sets need 28,290,312 source bytes. With a 28,000,000-byte cap, changing the camera angle changes which compromise makes sense.

| Closest surface | Wood 001 | Brick Wall 001 | Combined source bytes | Remaining bytes |
| --- | --- | --- | ---: | ---: |
| Worktop | 2K ZIP | 1K ZIP | 24,289,594 | 3,710,406 |
| Wall | 1K ZIP | 4K ZIP | 27,522,623 | 477,377 |

The script maximizes the selected surface’s resolution first, then the other surface’s resolution. The figures use the source sizes published in the metadata. A generated ZIP can have a different transfer size. Estimate decoded GPU memory separately.

## Try it with an MCP agent

> Use get_asset for acg-wood001 and ph-brick_wall_001. Check that both are CC0 textures. Use only ZIP labels in files with known sourceBytes. Choose one set per surface under a combined limit of 28,000,000 bytes, inclusive. Maximize the brick resolution first, then wood. Return the exact labels, totals, remaining bytes, authors and original source links. Fetch metadata only.

Check the file list before choosing. Wood 001 has an 8K headline resolution, but the highest ZIP listed through Horrd at the time of this example was 4K.

## Reproduce with Python

Run [texture_budget.py](texture_budget.py) from the repository root with Python 3.9 or newer. It makes two public metadata requests and uses the standard library.

```sh
python3 examples/texture_budget.py --priority wood
python3 examples/texture_budget.py --priority brick
python3 examples/texture_budget.py --bytes 28290312
```

The last command allows both 2K sets exactly. Catalog sizes and availability may change. For another material, browse the [PBR texture index](https://horrd.com/assets/textures/) and check its file choices before adapting the example.

## Find aluminum and aluminium PBR textures for a 30 MB scene

Suppose a foil wrapper sits in front of a smooth aluminum panel. A close shot of the wrapper and a close shot of the panel need different texture choices. With a **30,000,000-byte source limit**, these are the highest resolutions the planner can fit by giving the foreground surface first choice.

| Closest surface | Foil 001 | Metal 050 A | Combined source bytes | Remaining bytes |
| --- | --- | --- | ---: | ---: |
| Wrapper | 2K ZIP | 2K ZIP | 26,916,744 | 3,083,256 |
| Panel | 1K ZIP | 4K ZIP | 29,485,414 | 514,586 |

Try the two setups from the repository root. These commands read metadata only.

```sh
python3 examples/texture_budget.py --scene metal --priority foil --bytes 30000000
python3 examples/texture_budget.py --scene metal --priority panel --bytes 30000000
```

**Finding the materials.** Some catalogs use different spellings for the same metal. Search [aluminium](https://horrd.com/v1/assets?kind=Texture&q=aluminium&limit=50) and [aluminum](https://horrd.com/v1/assets?kind=Texture&q=aluminum&limit=50) with the Texture filter. Combine the results by asset ID so overlapping matches count once. For MCP, call `search_assets` with each spelling, `kind: "Texture"` and `limit: 50`. If a response has a next offset, use its revision for the next page of that query.

- For the wrapper, inspect [Foil 001](https://horrd.com/asset/acg-foil001) by [ambientCG](https://ambientcg.com/a/Foil001), CC0 1.0.
- For the panel, inspect [Metal 050 A](https://horrd.com/asset/acg-metal050a) by [ambientCG](https://ambientcg.com/a/Metal050A), CC0 1.0.

A brushed finish changes the calculation. At 4K, [Metal 051 A](https://horrd.com/asset/acg-metal051a) by [ambientCG](https://ambientcg.com/a/Metal051A), CC0 1.0, needs 37,721,515 source bytes on its own. Its 2K set plus the 2K wrapper fits at 29,224,174 bytes. Check the finish in the preview before choosing a resolution.

## Worktop materials and credits

- [Wood 001](https://horrd.com/asset/acg-wood001) by [ambientCG](https://ambientcg.com/a/Wood001), CC0 1.0.
- [Brick Wall 001](https://horrd.com/asset/ph-brick_wall_001) by Rob Tuytel and Dimitrios Savva for [Poly Haven](https://polyhaven.com/a/brick_wall_001), CC0 1.0.

If you choose to download the files, check the [current quota](https://horrd.com/v1/quota) first. See the [Blender material setup instructions](https://horrd.com/developers/#blender) for supported ZIPs.
