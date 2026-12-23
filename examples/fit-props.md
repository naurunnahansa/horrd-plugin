# Find small CC0 GLB models that fit a drawer

A desk drawer has 100 mm of usable width, 160 mm of depth and 50 mm of height. Which [free GLB models under 2 MB](https://horrd.com/models/small-glb/) fit individually at their published size?

| Model | Turn around the vertical axis | Width × depth × height after turning | GLB bytes | Triangles |
| --- | ---: | --- | ---: | ---: |
| [Ruler](https://horrd.com/asset/universal-home-628-collection22-cc0) | 90° | 23 × 157 × 3 mm | 868,616 | 4,800 |
| [Calculator](https://horrd.com/asset/universal-home-635-collection22-cc0) | 0° | 96 × 144 × 38 mm | 1,363,580 | 26,696 |

The ruler starts out 157 mm wide. Turning it swaps width and depth, leaving just 3 mm along the drawer's depth. The calculator fits as supplied. With a 10,000-triangle limit only the ruler qualifies.

## Try another space

Run [fit_props.py](fit_props.py) from the repository root with Python 3.9 or newer. Supply width, depth and height in millimetres.

```sh
python3 examples/fit_props.py 100 160 50
python3 examples/fit_props.py 100 160 50 --max-triangles 10000
```

The script reads the [compact catalog](https://horrd.com/models/small-glb/models.json) and prints JSON sorted by GLB bytes. It downloads no 3D files. Save the catalog and add `--manifest models.json` to work offline. Results here use revision `63ec982c03b4d84edb6133489025c82b594baab2ef60513dd47644f05299c65f`.

The check uses [published bounding dimensions](https://horrd.com/models/data/) and tests two upright orientations. It considers each item separately. Allow for clearance by reducing the usable dimensions. An angled placement might fit even when this check returns no matches. The size cutoff is strictly below 2,000,000 bytes per GLB. Both models are CC0 1.0.

## Ask an agent

> Read the public Horrd compact catalog at https://horrd.com/models/small-glb/models.json. Find CC0 props that fit a 100 × 160 × 50 mm drawer individually. Keep them upright and try a quarter turn if necessary. Show the orientation, dimensions, triangles and listing URL for each match. Which would you keep under 10,000 triangles? Use metadata only.
