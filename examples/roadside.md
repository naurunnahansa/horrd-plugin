# Free CC0 guardrail and traffic cone models for Blender and Three.js

## Place three traffic cones beside a guardrail in Blender

Use the two editable Blender projects to build a roadside detail for a game or render. The layout fits inside the guardrail’s 1.6 m width.

| Model | Choose on Horrd | Inside the archive |
| --- | --- | --- |
| [Highway guardrail](https://horrd.com/asset/universal-city-h218-highway-guardrail-cc0) | Source ZIP, 4.3 MB | `source/scene.blend` |
| [Traffic cone](https://horrd.com/asset/universal-city-h225-traffic-cone-cc0) | Source ZIP, 14.2 MB | `source/scene.blend` |

**Extract to separate folders.** Both archives use the same file name. These steps use the supplied Blender files with their packed textures.

1. Open the guardrail project. Leave `Guardrail_WBeam_Segment` at the origin.
2. In **File → Append**, open the cone’s `scene.blend`, enter **Object**, select both objects and append them. The orange body is a child of the rubber foot.
3. Select only `02 | Ballasted through-bore rubber foot`. In the Item panel set its location in metres to **X −0.50, Y −0.47, Z 0**. The orange body should follow.
4. Select both cone parts together. Press **Alt+D**, **X**, type **0.5**, then press **Enter**. Repeat once with the duplicate selected. Linked duplicates share the mesh, so editing one cone in Edit Mode updates all three.
5. Check the feet in top view. Their origins should sit at X = −0.50, 0 and +0.50 m. If a foot has no orange body, undo the duplication and select both parts before duplicating.

The guardrail origin passes through its posts. The beam projects about 154 mm toward negative Y. At Y = −0.47 m, the nearest edge of each foot clears the beam’s bounding box by **108 mm**. Adjacent bases have **84 mm** between them. These measurements use world axes in Blender 5.3.1 with the original rotations and scale. These are visual scene dimensions only.

## Place free CC0 roadside models in Three.js

Five copies of the [highway guardrail](https://horrd.com/asset/universal-city-h218-highway-guardrail-cc0) span eight metres. The model sits on the ground at Y = 0, but its bounding box extends from −70 mm to +154 mm on Z. Setting the origin on a line leaves the middle of that box about 42 mm off the line.

## Build an eight-metre run

Save the guardrail GLB as `guardrail.glb` in your web app's public folder. Copy [guardrail.mjs](guardrail.mjs) and [placement.mjs](placement.mjs) into the same source folder as this snippet. Use an existing Three.js scene with one unit per metre.

```js
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js'
import { guardrailRun } from './guardrail.mjs'

const { scene: rail } = await new GLTFLoader().loadAsync('/guardrail.glb')
const run = guardrailRun(rail)
scene.add(run)
```

The helper clones the loaded hierarchy five times and centers each section on Z = 0. Its bounding boxes meet along X, starting at zero. Rotate the whole group around its left end to follow another straight stretch. On a bend, check the ends visually for gaps. The calculation measures outer bounds, so it cannot establish that the joints interlock.

## Check the scale of eight street props

| CC0 model | Width X (m) | Height Y (m) | Depth Z (m) | GLB (MB) |
| --- | ---: | ---: | ---: | ---: |
| [Directional road board](https://horrd.com/asset/universal-city-h263-directional-road-board-cc0) | 12.972 | 9.526 | 2.024 | 6.54 |
| [Height restriction bar](https://horrd.com/asset/universal-city-h187-height-restriction-bar-cc0) | 1.800 | 1.056 | 0.208 | 5.38 |
| [Highway guardrail](https://horrd.com/asset/universal-city-h218-highway-guardrail-cc0) | 1.600 | 0.676 | 0.224 | 2.34 |
| [Traffic signal](https://horrd.com/asset/universal-city-h185-traffic-signal-cc0) | 1.126 | 1.272 | 0.467 | 9.60 |
| [Pedestrian signal](https://horrd.com/asset/universal-city-h186-pedestrian-signal-cc0) | 0.502 | 0.551 | 0.583 | 4.38 |
| [Traffic cone](https://horrd.com/asset/universal-city-h225-traffic-cone-cc0) | 0.416 | 0.750 | 0.416 | 7.67 |
| [Solar road beacon](https://horrd.com/asset/universal-city-h261-solar-road-beacon-cc0) | 0.383 | 0.991 | 0.339 | 4.42 |
| [Protective bollard](https://horrd.com/asset/universal-city-h175-protective-bollard-cc0) | 0.236 | 0.845 | 0.236 | 8.20 |

For a single prop, call `placeOnGround(prop, x, z, groundY)` on the detached scene before adding it to an untransformed parent. Use the mounting elevation for signal heads. The 1.272 m traffic signal height measures the model itself.

Measured in Chrome with Three.js 0.187.0 using `Box3.setFromObject(scene, true)` after GLTFLoader import at original scale. Values use world axes before rotation. MB means one million file bytes. Each local GLB matched its Horrd catalog SHA-256. Repeating the placement check on all eight files left the same footprint center and bottom elevation to within 0.001 mm. The [regression test](guardrail.test.mjs) uses a small offset box so it runs offline with Three.js installed.

[Explore the Horrd street model directory](https://horrd.com/models/streets/)

## How many draw calls do seven street lights need in Three.js?

For a low path light, choose the one-metre sidewalk post. For a taller fixture, the parking lot light takes four draw calls for an entire row of seven. The promenade post takes forty. Both tall models are just over four metres high.

| Free CC0 street light | Height | Seven clones | Instanced row | Triangles per row | GLB SHA-256 prefix |
|---|---:|---:|---:|---:|---|
| [Sidewalk light post](https://horrd.com/asset/universal-city-h260-sidewalk-light-post-cc0) | 1.000 m | 21 | 3 | 132,888 | `0db2421110b3` |
| [Parking lot light](https://horrd.com/asset/universal-city-h179-parking-lot-light-cc0) | 4.012 m | 42 | 4 | 105,602 | `470c9570d6cf` |
| [Promenade post light](https://horrd.com/asset/universal-city-h433-promenade-post-light-cc0) | 4.170 m | 280 | 40 | 167,384 | `8039c453abd9` |

Download one GLB from the table, save it as `street-light.glb` in your public folder and put [street-row.js](street-row.js) beside your scene code. Use a project with Three.js installed. The row is centred on X = 0 and spans 36 metres between the first and last origins.

```js
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js'
import { streetRow } from './street-row.js'

const gltf = await new GLTFLoader().loadAsync('/street-light.glb')
const lights = streetRow(gltf, 7, 6)
scene.add(lights)
```

The helper groups parts that share geometry and material, then copies their world transforms into each instance. The parking light has two heads sharing the same geometry. Its file stores 12,322 unique triangles. Rendering the second head adds 2,764 triangles per fixture, giving 15,086 × 7 = 105,602. Instancing saves draw calls while keeping all those triangles.

These three GLBs use emissive materials. Add a separate light or bake illumination if you want a pool of light on the pavement. For a long road, split the row into blocks so Three.js can cull blocks outside the camera view.

### Reproduce the comparison

Load the same GLB once for each test. In the first scene, clone `gltf.scene` seven times and offset each copy on X by −18, −12, −6, 0, 6, 12 or 18 metres. In the second scene, use the helper above. Render each separately and read `renderer.info.render.calls` and `renderer.info.render.triangles` immediately after each render.

Measured in Chrome using Three.js r188 WebGLRenderer, one hemisphere light, no shadows and no other geometry. An orthographic camera at (0, 5, 25) looking at (0, 2, 0) framed a 42 × 10.5 metre view. At 1024 × 256 pixels the two renders matched exactly for each fixture. Results cover a single camera view and draw calls only. Frame time depends on hardware, materials and other rendering passes.
