# Fit a workbench, tool chest and pegboard on a 3 m garage wall in Blender

Three copies of the [CC0 pegboard tool wall](https://horrd.com/asset/universal-home-963-collection39-cc0) fit above this [workbench](https://horrd.com/asset/universal-home-961-collection39-cc0). A fourth would extend 227 mm beyond the bench with 20 mm gaps. The [tool chest](https://horrd.com/asset/universal-home-962-collection39-cc0) fits on the right.

## Place the models

Use the left edge of the wall as X = 0. Align the width of each model to X. The positions below are **bounding box centers**. If an imported object's origin is offset, compensate for it when positioning the object.

| Object | Width | Center X in Blender metres |
| --- | ---: | ---: |
| Workbench | 2,025 mm | 1.047 |
| Tool chest | 856 mm | 2.5375 |
| Left pegboard | 548 mm | 0.479 |
| Middle pegboard | 548 mm | 1.047 |
| Right pegboard | 548 mm | 1.615 |

Leave a 50 mm gap between the floor props. The row spans 2,931 mm, leaving 34.5 mm at each end of the wall. Center the 1,684 mm panel row above the workbench with 170.5 mm left over on each side. Choose the height and depth for your scene. These measurements describe a virtual layout.

## Check the scene budget

Import the pegboard once and use **Alt+D** twice in Blender for linked duplicates. The three distinct GLBs total **34,556,200 bytes**. With all five objects visible, the full meshes total **581,678 triangles**. Removing the outer panels saves 251,736 triangles but uses the same three GLB files.

## Try it with an agent

> Read the [Horrd utility model catalog](https://horrd.com/models/utility/models.json). Use its CC0 workbench, tool chest and pegboard tool wall. Center the bench and chest on a 3,000 mm wall with 50 mm between them. Center three pegboards above the bench with 20 mm gaps. Give me the X coordinate of each bounding box center from the left edge, the combined size of the unique GLBs and the triangle count including repeated panels. Link each source page. Use metadata only.

## Run the calculation in Python

From the repository root, run [pegboard.py](pegboard.py) with Python 3. It fetches public measurements without downloading models.

```sh
python3 examples/pegboard.py
python3 examples/pegboard.py --wall 3200 --panels 2 --gap 40
```

The second layout leaves 134.5 mm at each end of the wall. For a related example, [rotate a compressor to fit a tire workshop](workshop.md).
