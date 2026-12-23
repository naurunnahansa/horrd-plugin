# How to budget CC0 bicycle models for a 3D street scene

A [bike share dock](https://horrd.com/asset/universal-city-h183-bike-share-dock-cc0) and a [repair stand](https://horrd.com/asset/universal-city-h184-bicycle-repair-stand-cc0) leave room for three copies of the **e-bike** under a 14 MB GLB limit and a 211,000 triangle limit. The cargo bike has fewer triangles, yet takes more bytes to download.

## Try it with an MCP agent

Use this prompt with the [Horrd plugin](../README.md) or a client connected to [Horrd MCP](https://horrd.com/developers/).

> Plan a bike station with one bike share dock, one bicycle repair stand and three copies of one bicycle model. Compare the step-through city bicycle, front cargo bicycle and e-bike. Use Horrd CC0 models only. Check the exact names, license, GLB bytes and triangles with get_asset. Count each file once and all five visible objects. Which options fit both 14,000,000 bytes and 211,000 triangles? Show the arithmetic and link each asset page. Stop at metadata. Do not download any models.

## Compare the three plans

All rows include the dock and repair stand. Together those two files use 9,851,012 bytes and 68,368 triangles. The links open the individual model pages.

| Bicycle used three times | Unique GLB bytes | Visible triangles | Fits both limits? |
|---|---:|---:|---|
| [Step-through city bicycle](https://horrd.com/asset/universal-city-h352-step-through-city-bicycle-cc0) | 14,806,656 | 214,252 | No, exceeds both |
| [Front cargo bicycle](https://horrd.com/asset/universal-city-h353-front-cargo-bicycle-cc0) | 17,871,784 | 192,370 | No, exceeds bytes |
| [E-bike](https://horrd.com/asset/universal-city-h354-e-bike-cc0) | 13,380,884 | 210,202 | Yes |

For the e-bike, fetch the 3,529,872-byte GLB once and reuse the mesh. That gives 9,851,012 + 3,529,872 = 13,380,884 bytes. Each visible copy contributes 47,278 triangles, so the scene contains 68,368 + 3 × 47,278 = 210,202 triangles.

These totals assume full detail and no other objects. They exclude the road surface, environment, application code and network overhead. Before placing the bicycles, check spacing and dock compatibility separately. The counts alone cannot predict GPU memory or frame rate.

## Reproduce the calculation

From the repository root, run [bike_station.py](bike_station.py) with Python 3.9 or later. It reads the public [model manifest](https://horrd.com/models/models.json) and prints JSON with the catalog revision, asset IDs, copy counts, totals and page links. It uses the standard library and makes no model file requests.

```sh
python3 examples/bike_station.py
python3 examples/bike_station.py --copies 3 --max-bytes 18000000 --max-triangles 200000
```

The second run gives the cargo bike enough download space and lowers the triangle limit. It becomes the only fit. To repeat the check offline, save the manifest and pass `--manifest models.json`.

The table uses the December 23, 2026 catalog revision `63ec982c03b4d84edb6133489025c82b594baab2ef60513dd47644f05299c65f`. The five models are CC0 1.0. The script is MIT licensed.

To adapt the example, choose different IDs from [street furniture](https://horrd.com/models/streets/) and [bicycles and public spaces](https://horrd.com/models/public-space/). Keep the fixture and bicycle lists distinct. Use the [model data guide](https://horrd.com/models/data/) to check units.
