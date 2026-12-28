# Three.js draw calls for 39 GLB models under 2 MB

The [return vent](https://horrd.com/asset/universal-home-235-collection2-cc0) has fewer triangles and a smaller file than the [griddle](https://horrd.com/asset/universal-home-367-collection9-cc0). In a single Three.js frame, the vent took 294 draw calls. The griddle took one.

The test measured all 39 [small CC0 GLBs](https://horrd.com/models/small-glb/) individually. The median was 11 draw calls. If your scene repeats a prop, measure the actual arrangement too. Instancing, shared materials and camera culling can all change the result.

## Four models below 10,000 catalog triangles

| Model | GLB bytes | Catalog triangles | Triangles submitted in one frame | Draw calls |
| --- | ---: | ---: | ---: | ---: |
| [Shop lightbox](https://horrd.com/asset/universal-city-h422-shop-lightbox-cc0) | 1,819,904 | 4,158 | 4,158 | 2 |
| [Glass balustrade](https://horrd.com/asset/universal-home-257-collection3-cc0) | 1,376,716 | 4,508 | 9,016 | 28 |
| [Ruler](https://horrd.com/asset/universal-home-628-collection22-cc0) | 868,616 | 4,800 | 9,600 | 4 |
| [Folded metal sconce](https://horrd.com/asset/universal-lighting-w03-fold-cc0) | 475,396 | 7,560 | 7,560 | 8 |

[Download the full results as CSV](glb-render-cost.csv). The file includes the SHA-256 of each tested GLB and two diagnostic runs. Draw calls and submitted triangles describe work sent to WebGL. Measure frame time on your target device separately.

## Why the totals differ

For all 39 files, the catalog count matched the sum of indexed triangles across the GLB mesh definitions. Ten frames submitted more triangles. Three checks explained the differences in this sample.

- **Repeated geometry.** The basket dolly has 24,366 triangles in eight mesh definitions. Its 49 mesh-bearing nodes produced 57 primitive instances and 49,656 triangles. [Compare the counts in PlayCanvas](playcanvas.md). The folding delivery crate also reused geometry.
- **Transmission.** For seven models, setting material transmission to zero in a separate run brought the frame count back to the scene count. For example, the ruler fell from 9,600 to 4,800. The default renderer draws extra geometry for its transmission pass.
- **Transparent surfaces.** On the dog waste station, setting `forceSinglePass` to true reduced 17,622 triangles to 15,126. The material changes were separate diagnostic runs from the original files. They can change appearance.

## Why a second wall light adds 15,120 triangles to a frame

The [small GLB hallway example](https://horrd.com/models/small-glb/) uses three files totaling 1,277,364 bytes. Clone the sconce and its geometry and textures stay shared. The extra lamp adds 7,560 triangles to the scene. Yet Three.js r187 submitted **15,120 more triangles** when we made that copy visible.

| Acrylic table | Visible sconces | Scene triangles | Submitted triangles | Draw calls |
| --- | ---: | ---: | ---: | ---: |
| Original | 1 | 30,252 | 60,504 | 24 |
| Original | 2 | 37,812 | 75,624 | 40 |
| Transmission set to zero | 1 | 30,252 | 30,252 | 12 |
| Transmission set to zero | 2 | 37,812 | 37,812 | 20 |

The acrylic material triggers another rendering pass. That pass includes the lamps even though the material belongs to the table. The second lamp therefore costs 16 extra draw calls in the original scene. With transmission disabled it costs eight. Changing the table material alters its appearance, so use that change to diagnose the cost before deciding how to simplify a scene.

To repeat the test, download the [rocker switch](https://horrd.com/asset/universal-home-221-collection2-cc0), [acrylic table](https://horrd.com/asset/universal-home-529-collection17-cc0) and [folded metal sconce](https://horrd.com/asset/universal-lighting-w03-fold-cc0). Save the GLBs under the local names below. Put [measure-hallway.mjs](measure-hallway.mjs) alongside [measure-model.mjs](measure-model.mjs) in a Three.js r187 project.

```js
import { WebGLRenderer } from 'three'
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js'
import { measureHallway } from './measure-hallway.mjs'

const renderer = new WebGLRenderer()
renderer.setSize(256, 256)
try {
  const loader = new GLTFLoader()
  const names = ['switch', 'table', 'sconce']
  const models = await Promise.all(names.map(async name =>
    (await loader.loadAsync('/' + name + '.glb')).scene))
  console.table(measureHallway(renderer, ...models))
} finally {
  renderer.dispose()
}
```

The test holds the camera framing constant and toggles the copy's visibility. Both runs returned identical counts. The three files matched the hashes in the CSV. The counts measure submitted work, including repeated passes, and do not tell you how many triangles contributed to the final pixels.

## Measure a local file

Use a browser project with Three.js 0.187.0 and WebGL 2. Save [measure-model.mjs](measure-model.mjs) beside this module and put a static GLB at `/prop.glb` on the same server. The helper resets renderer counters and draws to a dedicated square canvas.

```js
import { WebGLRenderer } from 'three'
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js'
import { measureModel } from './measure-model.mjs'

const renderer = new WebGLRenderer()
renderer.setSize(256, 256)
try {
  const { scene } = await new GLTFLoader().loadAsync('/prop.glb')
  console.table(measureModel(renderer, scene))
} finally {
  renderer.dispose()
}
```

The test used headless Chrome, an orthographic camera framing the whole model, one hemisphere light, original materials, no environment map, no shadow maps and no postprocessing. Each file was loaded from local storage and measured twice per run. The second frame matched the first for every file. The CSV's scene column sums indexed triangles for every visible mesh occurrence in these static files.

[Collection manifest](https://horrd.com/models/small-glb/models.json) revision `65f60456a2749c5628ddc912e1eabf4a3d02d8917d018c000c9c93b5a92d61a4`. Match file hashes when comparing another revision.
