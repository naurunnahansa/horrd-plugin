# Repeat a free CC0 privacy fence in Blender without doubling the posts

Five panels span **12.187 m** from outside edge to outside edge. For a 12 m gap, use four whole panels. They span 9.787 m and leave 2.213 m to divide between the ends or reserve for a custom section.

Download the [privacy fence panel GLB](https://horrd.com/asset/universal-city-h272-privacy-fence-panel-cc0). Import it into an empty Blender scene at its original scale. The file contains one panel and two posts. The posts share a mesh, and their centers sit at X = −1.2 m and +1.2 m.

## Set up two Array modifiers

For a five-panel run along world X, keep the imported transforms. Use **Constant Offset** with Y and Z set to zero. Turn off **Relative Offset** on both modifiers.

| Object | Array count | Constant X offset |
| --- | ---: | ---: |
| `Fence_Panel` | 5 | +2.4 m |
| `Fence_Post_R` | 5 | −2.4 m |
| `Fence_Post_L` | Leave unchanged | — |

The right post is rotated 180° around Z. Its local X axis points backwards, so a negative offset moves copies to the right. Applying the rotation before adding the modifier changes that sign.

In top view, check for six post centers at −1.2, 1.2, 3.6, 6.0, 8.4 and 10.8 m. If the posts go left while the panels go right, check the right post’s rotation and offset. If posts overlap at each joint, check that the left post has no Array modifier.

## Fit a straight run to your scene

Each panel adds 2,400 mm between post centers. The outer post edges add 187 mm once across the entire run. Use the same count on both arrays. For one panel, use the imported objects as they are.

| Panels | Posts | Outside span | Evaluated triangles |
| ---: | ---: | ---: | ---: |
| 2 | 3 | 4.987 m | 8,656 |
| 4 | 5 | 9.787 m | 16,992 |
| 5 | 6 | 12.187 m | 21,160 |
| 12 | 13 | 28.987 m | 50,336 |

Paste this into Blender’s Python Console to calculate a different clear width. Use whole millimetres.

```python
gap_mm = 12000
panels = max(0, (gap_mm - 187) // 2400)
span_mm = panels * 2400 + 187 if panels else 0
posts = panels + 1 if panels else 0
print(panels, "panels,", posts, "posts,", gap_mm - span_mm, "mm left")
```

I checked the four rows above in Blender 5.3.1 using evaluated mesh vertices and faces. Each panel contributes 3,848 triangles and each visible post adds 320. Counting the shared post mesh just once understates the geometry in the scene. See [how linked duplicates affect triangle counts](https://horrd.com/guides/blender-linked-duplicates/) for the distinction.

These measurements apply to a straight, level run of the original GLB. Corners and gates need their own clearances.
