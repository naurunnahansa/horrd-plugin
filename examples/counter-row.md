# Fit two free CC0 kitchen models on a 650 mm counter

The [immersion blender](https://horrd.com/asset/universal-home-344-collection8-cc0) is only 82 mm wide in its supplied pose. It lies flat, so it extends 372 mm from front to back. On a shallow shelf, turning it sideways can make room for the [food processor](https://horrd.com/asset/universal-home-345-collection8-cc0).

## A kitchen scene with 300 mm of usable depth

Take a 650 × 300 mm surface with 30 mm between props. Use the middle of the surface as the origin. Each X coordinate below locates the centre of a model's bounding box.

| GLB | Original width × depth × height (mm) | Turn around up axis | Placed width × depth (mm) | X (mm) |
| --- | --- | ---: | --- | ---: |
| Immersion blender | 82 × 372 × 78 | 90° | 372 × 82 | −132.5 |
| Food processor | 235 × 211 × 336 | 0° | 235 × 211 | 201 |

The blender spans X = −318.5 to 53.5 mm. The processor begins at 83.5 mm and ends at 318.5 mm. That leaves 6.5 mm at either end. Reserve more space for trim or animation by reducing the usable dimensions before running the example.

In Blender, turn the blender around Z. In Three.js, turn it around Y. Centre both footprints front to back, then align their lowest points with the surface. For an offset model origin, use the [Three.js bounding box helper](placement.mjs) after rotating the detached scene. Pass X in metres, Z = 0 and the surface height as groundY.

## Try a narrower shelf

Run this from the repository root with Python 3.9 or newer. The [row planner](counter_row.py) reads the [Horrd model index](https://horrd.com/models/models.json) once. It downloads no GLBs. You can also add `--manifest models.json` to use a saved copy.

```sh
python3 examples/counter_row.py --width 650 --depth 300 --gap 30 universal-home-344-collection8-cc0 universal-home-345-collection8-cc0
```

Change the width to 620 mm. Now the processor needs a quarter turn too. The row uses 372 + 30 + 211 = 613 mm. At 612 mm, the script reports the minimum width instead of overlapping the models.

For other props, copy IDs from [Horrd's model directory](https://horrd.com/models/). The script preserves their order, turns any prop that would overhang the front, then turns as few additional props as needed. It considers only 0° and 90° and assumes one row, equal gaps and the original scale. Add `--height` to check overhead clearance.

The example pair totals 8,785,528 GLB bytes and 129,178 catalog triangles. Repeating an ID adds a placement and counts its triangles again. The byte estimate assumes the scene reuses each downloaded file. Save the output revision and checksums to identify the versions you planned with.

Horrd's listings describe these as AI-assisted designs modeled in Blender. This example uses reported bounds for graphics layout. Inspect the imported geometry before final placement.

## Will a coffee station fit under a cabinet?

Imagine a café scene with 620 mm of counter width, 270 mm of depth and a shelf 350 mm above the surface. From [Horrd’s 11 free CC0 coffee models](https://horrd.com/models/coffee/), try a drip coffee maker, a grinder and a mug with 30 mm between props.

| Model | Width × depth × height in mm | Space above the model |
| --- | --- | --- |
| [Drip coffee maker](https://horrd.com/asset/universal-home-356-collection8-cc0) | 202 × 267 × 328 | 22 mm |
| [Coffee grinder](https://horrd.com/asset/universal-home-358-collection8-cc0) | 156 × 235 × 387 | 37 mm too tall |
| [Stoneware mug](https://horrd.com/asset/universal-home-044-kitchen-cc0) | 120 × 88 × 89 | 261 mm |

The row uses 538 mm of width and 267 mm of depth. A top view looks fine, but the grinder intersects the shelf. Turning the grinder around its up axis leaves its height unchanged.

Replace the grinder with a second mug and check the new layout from the repository root.

```sh
python3 examples/counter_row.py --width 620 --depth 270 --height 350 --gap 30 \
  universal-home-356-collection8-cc0 universal-home-044-kitchen-cc0 universal-home-044-kitchen-cc0
```

The three placements span 502 mm with 59 mm at each end and 22 mm above the tallest prop. Reusing the mug gives 91,160 catalog triangles from two GLBs totaling 8,230,372 bytes. To reproduce the collision, replace the first mug ID with `universal-home-358-collection8-cc0`.

The height check assumes every prop rests on the same surface. For a lid animation, subtract the required travel from the opening before testing. The script checks static bounds only.

## Which prop should you turn first?

Try a [stoneware mug](https://horrd.com/asset/universal-home-044-kitchen-cc0), a [French press](https://horrd.com/asset/universal-home-057-kitchen-cc0) and a [kettle](https://horrd.com/asset/universal-home-056-kitchen-cc0) on a 511 × 240 mm shelf. All three fit the depth before and after a quarter turn.

| Prop | Original width | Width after a turn | Width saved |
| --- | ---: | ---: | ---: |
| Mug | 120 mm | 88 mm | 32 mm |
| French press | 167 mm | 106 mm | 61 mm |
| Kettle | 232 mm | 164 mm | 68 mm |

With two 30 mm gaps the row spans 579 mm. You need to save 68 mm. Turning the mug first would still leave 36 mm to find. Turn the kettle alone and the row fits exactly.

```sh
python3 examples/counter_row.py --width 511 --depth 240 --gap 30 \
  universal-home-044-kitchen-cc0 universal-home-057-kitchen-cc0 universal-home-056-kitchen-cc0
```

First make any turns forced by depth. Then sort the remaining legal turns by width saved, largest first. Each costs one turn and the savings add up independently. If the largest two savings together fall short, no other pair can work. The same argument holds for any number of turns. The first prefix that fits therefore uses the fewest turns. This reasoning depends on keeping one row with fixed gaps.

Try 510 mm instead. The planner turns both the kettle and the French press, leaving a 450 mm row. It minimizes turns, so it may leave extra space.

### Check the greedy choice with Python

The [tests](test_counter_row.py) use `itertools.product` to try every orientation of three sample boxes for 25 shelf sizes. Exhaustive search takes 2ⁿ orientations for n boxes. Sorting the possible savings takes O(n log n) time. The planner uses `Decimal` for millimetre arithmetic so a CLI measurement just below a boundary does not round up through a binary float before comparison.

Run the tests offline from the repository root with Python 3.9 or newer.

```sh
python3 -m unittest discover -s examples -p 'test_counter_row.py'
```
