# Hang a CC0 plant from a ceiling in Three.js

The [trailing pothos in a hanging bowl](https://horrd.com/asset/universal-home-165-plants-cc0) hangs 857 mm below its mounting point. With the loop at 2.7 m, the lowest point is about 1.84 m above the floor. If you need a clear view across a room, try placing the plant over a sideboard.

## Align the loop

The vines extend farther on one side. Centering the whole GLB on a ceiling hook moves the loop about 7.6 mm along X and 6.3 mm along Z away from that hook. Use the top center of the mesh named `Loop` as the attachment point.

Download the GLB from the model page, save it as `pothos.glb` in your public folder and put [placement.mjs](placement.mjs) alongside your scene code. Start with an untransformed Three.js scene, one unit per metre and the floor at Y = 0.

```js
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js'
import { hangFromMount } from './placement.mjs'

const { scene: plant } = await new GLTFLoader().loadAsync('/pothos.glb')
plant.rotation.y = Math.PI / 2
const bounds = hangFromMount(plant, 'Loop', 1.2, 2.7, -0.8)
scene.add(plant)
console.log(bounds.min.y.toFixed(3)) // 1.843
```

Set the rotation before calling the helper. It moves the detached model without editing its geometry and returns its bounding box at placement time. For a different GLB, check that it has one named mesh at the top and that the center of that mesh is where you want to attach it.

## Check the drop

| Loop height | Lowest point above the floor |
| ---: | ---: |
| 2.400 m | 1.543 m |
| 2.700 m | 1.843 m |
| 3.000 m | 2.143 m |

The figures use Three.js r188 with the original GLB at its imported scale. The measured drop was 0.856804 m at 0°, 90° and 180° of Y rotation. The test file was 10,704,208 bytes with SHA-256 prefix `515130437830`. If you change the scale, read the returned bounds again.

[Browse more CC0 indoor plants and decor](https://horrd.com/models/decor/).
