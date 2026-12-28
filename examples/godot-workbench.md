# Godot 4 workbench collision with a usable lower shelf

A single box around a workbench is enough to stop a player walking through it. It also blocks an object that should slide under the shelf. This example gives the [CC0 workbench](https://horrd.com/asset/universal-home-961-collection39-cc0) nine simple boxes so a small object can pass underneath.

**Test status.** Checked against the positions of all 93 mesh parts in the GLB and five straight paths through the collision boxes. The scene has not been run in Godot. The checks omit physics margins, friction and gravity.

## Add collision to the workshop

1. Follow the [Godot workshop guide](https://horrd.com/godot/) to import the three GLBs. Download [workbench-collision.tscn](workbench-collision.tscn) using GitHub’s **Download raw file** button and put it in the project.
2. In the workshop scene, add a Node3D named Bench. Instance the workbench GLB and the collision scene as children of Bench. Keep both children at their original transforms. Move or rotate Bench to place the pair.
3. Remove the original single box if you made one. Select WorkbenchCollision and inspect its [CollisionShape3D children](https://docs.godotengine.org/en/stable/classes/class_collisionshape3d.html). Enter the scene with **Debug → Visible Collision Shapes** enabled to inspect the fit during play.

The collision scene contains only a StaticBody3D and nine boxes. It uses four uprights, the top, the shelf, the upper rails, the vise and the handle. Small gaps between shelf slats are filled. The rails share a single box. For an isolated visual check, compare the shelf box at Y = 0.250 m with the real rack at Y = 0.207–0.293 m.

## What passes under the bench?

Use a 180 mm wide test box. Move it straight along Z with its X center and bottom height fixed relative to Bench. The shelf collider begins 206 mm above the floor. A box starting 10 mm up with a height of 180 mm has 16 mm of clearance.

| Center X (mm) | Bottom Y (mm) | Height (mm) | Expected result |
| ---: | ---: | ---: | --- |
| 0 | 10 | 180 | Clear below the shelf |
| 0 | 10 | 220 | Hits the shelf |
| 0 | 310 | 250 | Clear between shelf and upper rails |
| 0 | 310 | 300 | Hits the upper rails |
| 627 | 10 | 180 | Hits the two right uprights along the path |

Save [check_workbench.py](check_workbench.py) beside the scene. Run `python3 check_workbench.py` to reproduce those intersections using Python 3.9 or newer. It reads the box sizes and positions directly from the text scene. Contact counts as blocked.

## Place all three models along a 3 m wall

The GLB origins differ. The workbench vise extends to the left, so placing its origin at the desired center shifts the model by 82.5 mm. With the wall at Z = 0 and the floor at Y = 0, try these translations in metres, keeping all three models upright at their default rotation and scale.

| Model | X | Y | Z |
| --- | ---: | ---: | ---: |
| Bench parent | 1.1295 | 0 | 0.340 |
| [Tool chest](https://horrd.com/asset/universal-home-962-collection39-cc0) | 2.5795 | 0 | 0.231 |
| [Pegboard](https://horrd.com/asset/universal-home-963-collection39-cc0) | 1.047 | 1.320 | 0 |

This leaves 50 mm between bench and chest, 34.5 mm at each end of the wall, and about 131 mm above the tallest point of the bench before the pegboard begins. The tool chest and pegboard need their own collision if players interact with them.

Measurements use the [model manifest](https://horrd.com/models/models.json) at revision `d7fe3169` and the original model vertices. The workbench GLB SHA-256 is `4ff8639a4c34dd8cf760fa6b47d05b577eb8940304da8259db866467d1816442`. Recheck the fit after changing the mesh or its origin. The models are CC0. This repository’s [MIT license](../LICENSE) applies to the example code and scene.
