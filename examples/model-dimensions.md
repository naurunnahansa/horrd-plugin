# Read GLB model dimensions in Python

A tire changer and a workbench both fit below a 2 m ceiling. Which will fit against a 1.5 m wall without turning it? Compare the widths before downloading either model.

| Model | Width | Depth | Height |
| --- | ---: | ---: | ---: |
| [Tire changer](https://horrd.com/asset/universal-city-h194-tire-changer-cc0) | 1,125.42 mm | 1,383.31 mm | 1,873 mm |
| [Workbench](https://horrd.com/asset/universal-home-961-collection39-cc0) | 2,025 mm | 857 mm | 975 mm |

The tire changer fits across the wall with about 375 mm left over. The workbench needs another 525 mm. These are bounding boxes for a scene. Allow separate space for movement and access.

## Look up both IDs with one request

From the repository root, run [model_dimensions.py](model_dimensions.py) with Python 3.9 or newer.

```sh
python3 examples/model_dimensions.py universal-city-h194-tire-changer-cc0 universal-home-961-collection39-cc0
```

The script reads the [JSON model manifest](https://horrd.com/models/models.json) once. It fetches no model files. Add `--manifest models.json` for a saved copy. Save the revision and GLB checksum with your scene if you need to reproduce it.

Use the named fields in `measurementsMm`. Descriptions vary in wording and units. In the standard upright pose, Blender's Z axis is up and the GLB's Y axis is up. The workbench therefore has an approximate Three.js size of `[2.025, 0.975, 0.857]` metres in X, Y, Z order. Recompute the box after scaling or rotating the object.

## Get model dimensions when an MCP response omits them

For a [folding chair](https://horrd.com/asset/universal-city-h054-event-folding-chair-cc0), call `get_asset` with `{"id":"universal-city-h054-event-folding-chair-cc0"}`. If `measurementsMm` is missing, match the returned ID and `files.GLB.sha256` to one row in the [measured model manifest](https://horrd.com/models/models.json). The checksum identifies the exact GLB edition. Other editions can have different bounds.

This shell example uses the equivalent REST detail response and jq. It requests only metadata. To use an MCP result directly, replace the first curl command with `cat asset.json`, where the file contains the tool's `structuredContent` object.

```sh
id=universal-city-h054-event-folding-chair-cc0
(
  curl -fsS "https://horrd.com/v1/assets/$id" || exit 1
  printf '\n'
  curl -fsS https://horrd.com/models/models.json
) | jq -es --arg id "$id" '
  .[0] as $asset |
  ($asset.files.GLB.sha256 // "") as $hash |
  [.[1].models[]? | select(.id == $id and $asset.id == $id
    and .license == "CC0-1.0" and $asset.license == .license
    and ($hash | test("^[0-9a-f]{64}$")) and .glb.sha256 == $hash)] |
  if length == 1 and (.[0].measurementsMm |
      [.width, .depth, .height] | all(type == "number" and . > 0))
  then .[0] | {name, page, measurementsMm}
  else error("No unique measured CC0 model for this GLB") end'
```

The chair is 491.96 mm wide. Six copies with five 50 mm gaps span **3,201.76 mm**. They miss a 3.2 m backdrop by 1.76 mm. Using 49 mm gaps gives a 3,196.76 mm row. These figures describe the visual layout of unrotated meshes.

## For agents

> Look up the tire changer and workbench in the [CC0 dataset](https://horrd.com/models/data/). Return width, depth and height in metres, include each listing URL and flag any missing measurements. Keep the original orientation and compare both widths to 1.5 m.

This manifest covers measured Horrd originals. If an ID is missing, inspect its source listing before using it. The script stops on unknown IDs instead of assigning a default size.

## Compare many CC0 models with one catalog request

Suppose a store scene needs two [glass display cases](https://horrd.com/asset/universal-city-h007-glass-display-case-cc0) and a [display plinth](https://horrd.com/asset/universal-home-559-collection18-cc0). Pass one ID per placement. The example reads the manifest once, groups repeated IDs locally and prints preview links in first-seen order.

```sh
python3 examples/model_dimensions.py --scene \
  universal-city-h007-glass-display-case-cc0 \
  universal-home-559-collection18-cc0 \
  universal-city-h007-glass-display-case-cc0
```

| Model | Copies | GLB bytes fetched once per ID | Catalog triangles across copies |
| --- | ---: | ---: | ---: |
| Glass display case | 2 | 3,232,224 | 2,272 |
| Display plinth | 1 | 20,629,012 | 900 |
| Total | 3 | 23,861,236 | 3,172 |

The plinth has fewer triangles than one display case but takes over six times as many bytes. If download size matters, compare both columns. The byte estimate assumes you reuse each loaded GLB. The triangle estimate counts placements. [Rendering passes](glb-render-cost.md) can increase the work per frame.

For a larger shortlist, save the [model index](https://horrd.com/models/models.json) once and add `--manifest models.json` to reuse it offline. Record its revision. A hundred different IDs produce nine contact sheet links with up to twelve models each. The script fetches no previews or 3D files. Open only the sheets you need. Sheet requests use the current catalog, so an older snapshot may contain retired IDs.

For searches that return the same candidate more than once, deduplicate the IDs before using this mode. Repeat an ID only when you intend to place another copy. Check the [asset detail endpoint](https://horrd.com/developers/) separately for current download options and for assets outside the measured collection.
