# Find free CC0 stage equipment and building entrances with Horrd

A scene brief might ask for “front steps” or a “concert stage”. Search for the parts you need, then check their dimensions. The two examples below use the public catalog and require no model downloads.

## Which front steps fit a shallow porch?

Try this prompt in Claude Code or Codex with the Horrd plugin installed.

> Find a CC0 GLB for front steps in a game scene. I have 1,250 mm of width and 1,100 mm of depth. Compare “brownstone stoop” and “porch stair” in their original orientation. Show the remaining space on each axis and link to the model pages. Use metadata only.

The [porch stair](https://horrd.com/asset/universal-city-h299-porch-stair-cc0) fits. Its 1,198 × 1,033.23 mm footprint leaves 52 mm across the width and 66.77 mm in depth. The [brownstone stoop](https://horrd.com/asset/universal-city-h214-brownstone-stoop-cc0) measures 1,908 × 4,003.81 mm. It exceeds the width by 658 mm and the depth by 2,903.81 mm. Both measurements include protrusions. Check the landing height separately before aligning the doorway.

Browse [building entrances and facades](https://horrd.com/models/buildings/) or inspect the [measured building models](https://horrd.com/models/buildings/models.json).

## How much of a stage does a mic stand occupy?

> Find a portable stage deck and a boom microphone stand in Horrd. Compare their bounding boxes. Can I center the stand on one deck and leave 50 mm on every side? Give the model links and show the calculation. Use metadata only.

The [stage deck](https://horrd.com/asset/universal-city-h046-portable-stage-deck-cc0) is 1,000 mm square. The [boom microphone stand](https://horrd.com/asset/universal-city-h058-boom-microphone-stand-cc0) spans 923.78 mm on each horizontal axis. Centering its bounding box leaves **38.11 mm per side**. A 50 mm margin needs a square at least 1,023.78 mm wide. This comparison includes the boom arm. It cannot tell you the tripod’s floor contact area.

Browse [stage lighting and audio equipment](https://horrd.com/models/events/) or inspect the [measured stage models](https://horrd.com/models/events/models.json).

## Search terms for the remaining props

Use the right column as the query for `search_assets` with `kind` set to `Model` and `provider` set to `horrd`. These names also work in the [public REST search](https://horrd.com/v1/assets?provider=horrd&kind=Model&q=mixing%20console&limit=3).

| Scene brief | Catalog query |
|---|---|
| Stage spotlight with a moving head | moving head light |
| Audio mixer | mixing console |
| Disco ball | mirror ball |
| Shop display window | storefront bay |
| Revolving door | revolving entrance |
| Rainwater tank | rainwater cistern |

Check the returned ID with `get_asset` and match it to the collection data before using dimensions. Confirm the CC0 license and the GLB file option. A search result alone does not establish fit. The examples describe virtual props only.
