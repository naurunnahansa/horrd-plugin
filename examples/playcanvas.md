# Check GLB triangles in PlayCanvas before filling a scene

A single [basket dolly](https://horrd.com/asset/universal-city-h418-basket-dolly-cc0) fits under a 25,000 triangle limit if you count stored geometry. Put one in a scene and the count rises to 49,656. For a supermarket aisle with four dollies, budget 198,624 triangles before culling.

We loaded all 39 [free CC0 GLB models below 2 MB](https://horrd.com/models/small-glb/) as container assets in PlayCanvas Engine 2.25.0. All 39 instantiated in Chrome. For 37 models the catalog and scene counts matched. Two reused geometry.

| Model | Stored triangles | Scene triangles | PlayCanvas mesh instances |
| --- | ---: | ---: | ---: |
| [Basket dolly](https://horrd.com/asset/universal-city-h418-basket-dolly-cc0) | 24,366 | 49,656 | 57 |
| [Folding delivery crate](https://horrd.com/asset/universal-city-h340-folding-delivery-crate-cc0) | 13,550 | 16,426 | 8 |
| [Return vent](https://horrd.com/asset/universal-home-235-collection2-cc0) | 14,808 | 14,808 | 294 |
| [Griddle](https://horrd.com/asset/universal-home-367-collection9-cc0) | 20,588 | 20,588 | 1 |

[See all 39 measurements, file sizes and SHA-256 hashes](playcanvas.csv).

The dolly stores eight meshes. Its scene has 49 nodes that refer to those meshes. Some meshes have several primitives, so the engine creates 57 mesh instances. The crate stores six meshes and references them eight times. Reusing geometry keeps a file small even when the scene has many repeated parts.

## What changes across the full directory?

We checked the default scene tree of 1,380 GLBs in the [Horrd model directory](https://horrd.com/models/). For each mesh reference, we summed the triangle lists in its primitives. In 39 files the scene count was higher than the stored count. We loaded those 39 files in PlayCanvas and confirmed every difference. This group overlaps the under-2-MB sample by two files, the dolly and the crate.

Eighteen models crossed a 25,000-triangle limit. For example, the [commercial range](https://horrd.com/asset/universal-city-h040-commercial-range-cc0) went from 7,922 stored triangles to 25,442 in the scene. The [tray return station](https://horrd.com/asset/universal-city-h044-tray-return-station-cc0) went from 11,508 to 46,104.

[Compare the 39 differences by GLB hash](reused-meshes.csv) or [filter the 36 models under a 10,000-triangle scene limit](https://naurunnahansa.github.io/horrd-plugin/triangle-budget/).

## Check one local file

1. Download a GLB from one of the model pages. Save it as `model.glb` in an empty folder.
2. Copy this into `index.html` in that folder. It loads the engine from unpkg and the GLB from your local server.
3. Run `python3 -m http.server 8080 --bind 127.0.0.1` in the folder. Open [the local page](http://127.0.0.1:8080/) in a WebGL 2 browser. The page prints the counts and releases the model.

```html
<!doctype html>
<meta charset="utf-8">
<title>PlayCanvas GLB triangle check</title>
<canvas hidden></canvas>
<output>Loading model…</output>
<script src="https://unpkg.com/playcanvas@2.25.0/build/playcanvas.min.js"
        integrity="sha256-FbG/7JmsjQOH4r7LaPGERqyamdyxbc2DIcZNEJ5i6v0="
        crossorigin="anonymous"></script>
<script>
const app = new pc.Application(document.querySelector('canvas'));
app.start();

async function check(url) {
    const asset = await new Promise((resolve, reject) => {
        app.assets.loadFromUrl(url, 'container', (err, asset) => {
            if (err) reject(new Error(String(err)));
            else resolve(asset);
        });
    });
    const root = asset.resource.instantiateRenderEntity();
    app.root.addChild(root);
    try {
        const instances = root.findComponents('render').flatMap(c => c.meshInstances);
        let triangles = 0;
        for (const instance of instances) {
            const primitive = instance.mesh.primitive[0];
            if (primitive.type !== pc.PRIMITIVE_TRIANGLES || primitive.count % 3) {
                throw new Error('Expected a triangle list');
            }
            triangles += primitive.count / 3;
        }
        return { instances: instances.length, triangles };
    } finally {
        root.destroy();
        asset.unload();
        app.assets.remove(asset);
    }
}
const result = document.querySelector('output');
check('model.glb').then(({ instances, triangles }) => {
    result.textContent = instances + ' mesh instances, ' + triangles + ' triangles';
}).catch(error => {
    result.textContent = error.message;
}).finally(() => app.destroy());
</script>
```

## Scope of the test

We used local files matching the [Horrd manifest](https://horrd.com/models/small-glb/models.json) on December 28, 2026, revision `d7fe3169`. We checked the default GLB scene by summing triangle lists at each mesh reference. All 39 totals agreed with PlayCanvas and the scene column in the [Three.js comparison](glb-render-cost.md).

This measures instantiated geometry before visibility, shadows or extra rendering passes. Use a frame profiler to assess draw calls and frame time. We tested the browser engine only. The PlayCanvas Editor import pipeline and visual appearance remain untested.
