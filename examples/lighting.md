# Which free GLB lamps include lights in Blender and Three.js?

Of [60 CC0 light fixtures](https://horrd.com/models/lighting/), **39 imported with light objects** and 21 imported without them. Seventeen added exactly one light. If a room looks unexpectedly bright after import, check how many lights came in with the furniture before adding another.

[Compare all 60 fixtures in the CSV](lighting.csv) by point lights, spotlights, GLB bytes and triangles. Each row links to the model and includes its file hash.

## Light a dining area with four imported lights

For three pendants above a counter and a reading lamp by a chair, try three copies of the [enamel pendant](https://horrd.com/asset/universal-lighting-p01-bell-cc0) and one [arched reading lamp](https://horrd.com/asset/universal-lighting-f01-arc-cc0). Each pendant brings one point light. The reading lamp brings one spotlight. Loading the two distinct files once takes 7,804,908 bytes. Duplicate the complete pendant hierarchy twice to get all three lights.

Swapping the three pendants for one [glass ring chandelier](https://horrd.com/asset/universal-lighting-c02-halo-cc0) takes the room from four to **20 light objects**. The chandelier has 19 point lights by itself. This measures scene contents. Frame rate and brightness also depend on the renderer, exposure, materials, shadows and placement.

| Fixture | Point | Spot |
| --- | ---: | ---: |
| [Portable lantern](https://horrd.com/asset/universal-home-826-collection32-cc0) | 0 | 0 |
| [Cluster pendant](https://horrd.com/asset/universal-home-835-collection32-cc0) | 3 | 0 |
| [Paper lantern floor lamp](https://horrd.com/asset/universal-lighting-f03-reed-cc0) | 3 | 0 |
| [Ceramic bedside lamp](https://horrd.com/asset/universal-lighting-l01-flora-cc0) | 4 | 0 |
| [Mushroom table lamp](https://horrd.com/asset/universal-lighting-l02-cap-cc0) | 0 | 6 |
| [Opal globe chandelier](https://horrd.com/asset/universal-lighting-c01-branch-cc0) | 6 | 0 |

## Why does my GLB lamp glow but leave the desk dark in Three.js?

The [free CC0 banker lamp](https://horrd.com/asset/universal-home-823-collection32-cc0) has two emissive materials and zero light objects. In a plain Three.js WebGLRenderer scene, the glowing glass is visible but the desk still needs a light. Download the GLB, save it as `banker.glb` and try this with Three.js imported as `THREE`, a `GLTFLoader` named `loader` and your scene named `world`.

```js
function lightBankerLamp(root) {
  let bulb
  root.traverse(o => {
    if (o.isMesh && o.material?.name === 'Warm filament diffuser') bulb = o
  })
  if (!bulb) throw new Error('Expected the Horrd banker lamp diffuser')
  const existing = bulb.children.find(o => o.name === 'Desk fill')
  if (existing) return existing
  const light = new THREE.PointLight(0xffdda8, 0.6)
  light.name = 'Desk fill'
  bulb.geometry.computeBoundingBox()
  bulb.geometry.boundingBox.getCenter(light.position)
  bulb.add(light)
  return light
}

const { scene: lamp } = await loader.loadAsync('banker.glb')
world.add(lamp)
const fill = lightBankerLamp(lamp)
```

Toggle `fill.visible` to see what the point light contributes. It sits at the centre of the diffuser's local bounding box, so moving the lamp moves the light too. The material name is specific to this file. For another model, inspect its materials and existing lights first.

**What changed in the render?** We placed the lamp at its original scale on a white, rough MeshStandardMaterial plane in Three.js r188. With no other lights, environment map or shadows, a tabletop pixel 25 cm to the right of the origin went from RGB (0, 0, 0) to (250, 217, 165) and back to black when we hid the point light. These are screen values for that test. Adjust the intensity for your exposure. If you turn on shadows, check whether the shade blocks the light.

## Inspect your own GLB offline

Save [glb_lights.py](glb_lights.py) beside a local GLB. Python 3.9 or newer is enough. The script reads the JSON header and does no networking.

```sh
python3 glb_lights.py lamp.glb
python3 glb_lights.py --scene 1 room.glb
```

The checker follows the default scene, falling back to scene 0. It counts each reachable node referencing a KHR_lights_punctual light, including multiple nodes sharing one definition. Unused definitions and emissive surfaces are excluded. A zero count still allows a glowing material. This is a metadata check and does not validate the geometry.

In Blender, import the GLB into an empty scene. In the Python Console, run the following to see which lights came with it.

```python
from collections import Counter
Counter(o.data.type for o in bpy.context.scene.objects if o.type == 'LIGHT')
```

In Three.js, inspect the returned scene before adding it to your world.

```js
const { scene } = await loader.loadAsync('lamp.glb') // GLTFLoader
const lights = []
scene.traverse(o => { if (o.isLight) lights.push(o) })
console.table(lights.map(o => ({ name: o.name, type: o.type, intensity: o.intensity })))
```

## How many lights does Babylon.js import from a GLB?

The [mushroom table lamp](https://horrd.com/asset/universal-lighting-l02-cap-cc0) weighs less than 2 MB but adds **six spotlights**. The larger [arched reading lamp](https://horrd.com/asset/universal-lighting-f01-arc-cc0) adds just one. If you want to place every light yourself, the [portable lantern](https://horrd.com/asset/universal-home-826-collection32-cc0) imports with none.

To count lights before loading a room, save [babylon-lights.cjs](babylon-lights.cjs) and a trusted self-contained GLB in an empty folder. From that folder, run these commands with Node.js and replace `lamp.glb` with your filename.

```sh
npm install --prefix . --ignore-scripts babylonjs@9.40.0 babylonjs-loaders@9.40.0
node babylon-lights.cjs lamp.glb
```

The `--prefix .` flag keeps the packages in this folder even when it sits inside another npm project. For the next GLB, rerun just the `node` command with the new filename.

The script starts an empty scene with Babylon’s NullEngine, imports the GLB and counts the light objects in `scene.lights`. Check the SHA-256 in the output against [the twelve tested files](babylon-lights.csv). Five fixtures imported without lights. The other seven added 35 point lights and seven spotlights in total.

The counts agreed with Blender and Three.js for all twelve files tested on December 29, 2026. This checks the imported scene graph. It does not measure brightness, shadows or rendering speed.

## How we checked the results

On December 27, 2026 we matched the SHA-256 of every local GLB to the [lighting manifest](https://horrd.com/models/lighting/models.json) at catalog revision `a79e1529`. We imported each file separately into Blender 5.3.1 and Three.js 0.187.0 in Chrome. Both importers and the Python checker agreed for every model, with 89 point lights and 53 spotlights across the set. The CSV records that snapshot. Check the hash before comparing a newer file.
