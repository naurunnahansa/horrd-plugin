# Free airport terminal props for Blender and Three.js

A check-in desk, two baggage trolleys and a glass speed gate fit in a five-metre prop lineup with 150 mm between bounding boxes. The row uses **4,806.21 mm** of width and **139,744 triangles**. You need three CC0 GLB files totalling **13,645,692 bytes** if you load the trolley once.

[Preview all three props together](https://horrd.com/v1/contact-sheet?ids=universal-city-h188-check-in-desk-cc0,universal-city-h111-airport-baggage-trolley-cc0,universal-city-h087-glass-speed-gate-cc0) in the same order as the table. The measurements describe a virtual asset lineup for comparing scale. They do not establish usable passage widths or an operational airport layout.

| Model | Width in mm | Depth in mm | GLB bytes | Triangles per copy |
| --- | ---: | ---: | ---: | ---: |
| [Check-in desk with baggage scale](https://horrd.com/asset/universal-city-h188-check-in-desk-cc0) | 1,856.41 | 2,405.85 | 3,229,860 | 37,688 |
| [Airport baggage trolley](https://horrd.com/asset/universal-city-h111-airport-baggage-trolley-cc0) | 683.90 | 998.76 | 9,084,644 | 36,244 |
| [Glass speed gate](https://horrd.com/asset/universal-city-h087-glass-speed-gate-cc0) | 1,132.00 | 1,524.70 | 1,331,188 | 29,568 |

## Try the calculation

Run [airport_row.py](airport_row.py) from the repository root with Python 3.9 or newer. It uses the standard library and [model_dimensions.py](model_dimensions.py). One request reads the [commercial interiors manifest](https://horrd.com/models/commercial-interiors/models.json). No key or model download is required.

```sh
python3 examples/airport_row.py --width-mm 5000 --gap-mm 150 --triangles 150000 --max-bytes 14000000
```

Pass `--manifest path/to/models.json` to repeat the calculation offline. The output includes the catalog revision, model links, checksums and preview link.

**What changes if you make the row six metres wide?** A third trolley brings the span to 5,640.11 mm and the triangle count to 175,988. The original 150,000-triangle limit still allows only two. Try this to fit three with the same file budget.

```sh
python3 examples/airport_row.py --width-mm 6000 --triangles 180000
```

## Position the models by their bounds

Use the left edge of the row as X = 0. For the five-metre example, align the desk, two trolleys and gate at X = 928.205, 2,348.36, 3,182.26 and 4,240.21 mm respectively. The final 193.79 mm is empty space at the right edge.

These are bounding-box centres. After importing at original scale, measure each object's world bounds, including child meshes. Move the root by the difference between the target centre and the current centre. Convert millimetres to metres by dividing by 1,000. Align the lowest point with the floor along Z in Blender or Y in Three.js. Keep the original rotation to preserve the measured widths.

## Prompt for an asset agent

> Use the Horrd commercial interiors manifest. Find the check-in desk, airport baggage trolley and glass speed gate by their exact IDs from the listing URLs above. Verify CC0-1.0 for each. With a 5,000 mm row, 150 mm gaps, 14,000,000 GLB bytes and 150,000 triangles, maximize the trolley count after reserving one desk and one gate. Charge a reused mesh once for bytes and once per copy for triangles. Show the limiting constraints and the three source pages. Use metadata only.

For a departure lounge, see the [linked waiting seats](https://horrd.com/asset/universal-city-h017-linked-waiting-seats-cc0). For baggage claim, see the [curved carousel section](https://horrd.com/asset/universal-city-h189-baggage-carousel-bend-cc0). Both are separate from the example budget.
