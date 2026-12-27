# Place free CC0 roadside models in Three.js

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
