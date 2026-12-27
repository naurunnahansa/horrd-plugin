# Fit three CC0 garage models along a four-metre wall

Rotate the air compressor a quarter turn around its vertical axis. It takes up **478 mm** of wall space instead of **1,019.93 mm**. The tire rack and changer can both stay in their original orientations.

| [Horrd workshop models](https://horrd.com/models/service-stations/) | Original width × depth (mm) | Width along wall (mm) |
|---|---:|---:|
| [Tire rack](https://horrd.com/asset/universal-city-h195-tire-rack-cc0) | 1,803 × 682 | 1,803 |
| [Tire changer](https://horrd.com/asset/universal-city-h194-tire-changer-cc0) | 1,125.42 × 1,383.31 | 1,125.42 |
| [Air compressor](https://horrd.com/asset/universal-city-h197-air-compressor-cc0) | 1,019.93 × 478 | 478 |

Reserve 100 mm at either end and between adjacent props. Those four gaps add 400 mm. The row starts at 4,348.35 mm wide. Turning the compressor brings it down to 3,806.42 mm, leaving **193.58 mm** to distribute. The changer sets the depth at 1,383.31 mm. Turning the rack would put its 1,803 mm side across a strip only 1,500 mm deep.

## Try it with an agent

> Use the [Horrd service station catalog](https://horrd.com/models/service-stations/models.json) to fit a tire rack, tire changer and air compressor in one row for a Blender scene. Allow 4,000 mm along the wall and 1,500 mm of depth. Leave 100 mm between props and at both ends of the row. Use the full depth. Check CC0, compare all eight combinations of 0° and 90° turns, then show the spare width and link each model. Use metadata only.

## Check the result in Python

Run [workshop.py](workshop.py) from the repository root with Python 3. It reads the current catalog using the standard library. No model downloads or account are needed.

```sh
python3 examples/workshop.py
python3 examples/workshop.py --width 3800
python3 examples/workshop.py --width 4500
```

The narrower wall misses by 6.42 mm. The wider one allows three layouts, including a shallower arrangement just 1,125.42 mm deep. These are bounding boxes for a virtual scene. The calculation omits aisles, working space, and front and rear margins.
