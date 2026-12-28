# Nagi Mart gas station and grocery store 3D models by camera view

Start with a photo in the [Nagi Mart gallery](https://horrd.com/demos/nagi/). Each row lists the featured CC0 props for that view. Open a model to get the GLB or editable Blender source. The individual files omit the scene layout, lighting and animation.

## Build a checkout under 20 MB

The two checkout views share a receipt printer. Downloading each featured model once gives you the snack warmer, terminal, printer, chocolate bar and scanner in **18,131,664 bytes**. Reuse the same printer in both shots and save 4,740,656 bytes. For a tighter budget, start with just the terminal and scanner at 7,574,436 bytes.

## How many triangles are in a grocery aisle?

The shelving, refrigerator and basket dolly in [the market view](https://horrd.com/demos/nagi/#market) store 71,702 triangles. Their GLBs reuse meshes internally. Importing each file once brings the total to **138,612 scene triangles**. Add a second shelving bay and the scene reaches 186,644 triangles without downloading another GLB.

For a smaller shot, frame just the [produce stand](https://horrd.com/demos/nagi/#produce). For more props, browse the [grocery store](https://horrd.com/models/grocery/) and [gas station](https://horrd.com/models/service-stations/) collections.

## Find a prop in the gallery

| Photo | Featured models | GLB bytes | Scene triangles |
|---|---|---:|---:|
| [Across the road](https://horrd.com/demos/nagi/#road) | [Vending machine](https://horrd.com/asset/universal-city-h415-beverage-vending-machine-cc0), [Storefront bay](https://horrd.com/asset/universal-city-h211-storefront-bay-cc0), [Fuel island canopy](https://horrd.com/asset/universal-city-h307-fuel-island-canopy-cc0), [Fuel dispenser](https://horrd.com/asset/universal-city-h191-fuel-dispenser-cc0) | 28,682,668 | 108,746 |
| [Inside the market](https://horrd.com/demos/nagi/#market) | [Gondola shelving](https://horrd.com/asset/universal-city-h025-gondola-shelving-bay-cc0), [Drinks refrigerator](https://horrd.com/asset/universal-city-h031-merchandising-refrigerator-cc0), [Basket dolly](https://horrd.com/asset/universal-city-h418-basket-dolly-cc0) | 11,782,184 | 138,612 |
| [The forecourt](https://horrd.com/demos/nagi/#pumps) | [Fuel island canopy](https://horrd.com/asset/universal-city-h307-fuel-island-canopy-cc0), [Fuel dispenser](https://horrd.com/asset/universal-city-h191-fuel-dispenser-cc0), [Pump island](https://horrd.com/asset/universal-city-h309-pump-island-cc0) | 25,385,192 | 81,306 |
| [Local produce](https://horrd.com/demos/nagi/#produce) | [Produce stand](https://horrd.com/asset/universal-city-h026-sloped-produce-stand-cc0) | 9,181,144 | 39,316 |
| [At the till](https://horrd.com/demos/nagi/#checkout) | [Hot snack warmer](https://horrd.com/asset/universal-city-h416-hot-snack-warmer-cc0), [Point of sale terminal](https://horrd.com/asset/universal-city-h019-point-of-sale-terminal-cc0), [Receipt printer](https://horrd.com/asset/universal-city-h021-receipt-printer-cc0) | 11,305,292 | 107,846 |
| [Delivery stop](https://horrd.com/demos/nagi/#bicycle) | [City bicycle](https://horrd.com/asset/universal-city-h352-step-through-city-bicycle-cc0), [Courier bag](https://horrd.com/asset/universal-city-h355-bicycle-courier-bag-cc0) | 13,520,400 | 94,828 |
| [The noodle aisle](https://horrd.com/demos/nagi/#aisle) | [Gondola shelving](https://horrd.com/asset/universal-city-h025-gondola-shelving-bay-cc0), [Storefront bay](https://horrd.com/asset/universal-city-h211-storefront-bay-cc0), [Cup noodles](https://horrd.com/asset/universal-city-h384-cup-noodles-cc0) | 23,651,944 | 94,868 |
| [On the counter](https://horrd.com/demos/nagi/#counter) | [Receipt printer](https://horrd.com/asset/universal-city-h021-receipt-printer-cc0), [Chocolate bar](https://horrd.com/asset/universal-city-h400-chocolate-bar-cc0), [Barcode scanner](https://horrd.com/asset/universal-city-h020-barcode-scanner-cc0) | 11,567,028 | 87,300 |

Each row counts one copy of each featured GLB before culling. The playable tour uses its own optimized scene. The JSON keeps stored counts in `triangles` and counts repeated mesh references in `scene_triangles`. [Check the measurements in PlayCanvas](../examples/playcanvas.md). The GLB sizes describe transfers. Rendering and texture memory depend on your scene and engine.

## Compare any pair of shots offline

Save the [shot list and model data](nagi.json) as `nagi.json` next to this Python script. The example totals the two checkout views. Change the keys to `road` and `pumps` to plan an exterior. No network requests or model downloads are needed.

```python
import json
from pathlib import Path

data = json.loads(Path(__file__).with_name("nagi.json").read_text(encoding="utf-8"))
shots = ["checkout", "counter"]
ids = {model for shot in shots for model in data["shots"][shot]}
models = [data["models"][key] for key in sorted(ids)]
print(len(models), "unique models")
print(sum(m["glb_bytes"] for m in models), "GLB bytes")
print(sum(m["scene_triangles"] for m in models), "scene triangles")
for model in models:
    print(model["name"], model["page"])
```

For an assistant connected to [Horrd MCP](https://horrd.com/developers/#connect-mcp), try this prompt with the JSON attached.

> Combine the road and pumps shots. List each model once, check the current file size and checksum with get_asset, and flag any changes from the supplied list. Which models do both views share? Stop before downloading files.

Sizes and SHA-256 values come from [Horrd’s catalog](https://horrd.com/assets/catalog.json) on 28 December 2026. Check the [file allowance](https://horrd.com/v1/quota) before fetching several models.
