# Show one GLB model multiple times in React Three Fiber

If your three chairs turn into one when you reuse a loaded scene, give each chair its own scene graph. This small Vite app loads a [CC0 guest chair from Horrd](https://horrd.com/asset/universal-city-h002-stackable-guest-chair-cc0) once. Drag to orbit the row or change the gap from 0 to 35 cm.

[Try the browser demo](https://naurunnahansa.github.io/horrd-plugin/react-three-fiber/). Select Load 3D example to fetch the model from Horrd.

## Run locally

Use Node.js 22.12 or newer. From the repository root run

```sh
cd examples/react-three-fiber
npm ci
node fetch-chair.mjs
npm run dev
```

Open the local address Vite prints. The download script verifies the 5,169,724-byte GLB against a pinned SHA-256 digest. Run it once. It refuses to overwrite an existing file. The scene reads the local copy, so adjusting the slider sends no requests to Horrd.

## Why the copies stay visible

A Three.js object can have only one parent. Rendering the same object with several [primitive elements](https://r3f.docs.pmnd.rs/api/objects) moves it between parents. In [main.jsx](main.jsx), each [Drei Clone](https://drei.docs.pmnd.rs/abstractions/clone) has its own transform while sharing geometry and materials. Editing a shared material affects all three seats.

The loader returns a Y-up scene in metres. The example measures the geometry once with `Box3`, centers it on X and Z, and puts the lowest point at Y = 0. The wrapper groups preserve the imported root transform.

For a 12 cm gap, a 0.5789 m chair needs a center spacing of 0.6989 m. The full row spans about 1.977 m. At 35 cm the row spans about 2.437 m. These are bounding-box gaps, so the space between curved seats may look wider.

## Check the cost

In browser developer tools, open Network, filter for `guest-chair.glb`, then reload. There should be one file request. Move the slider and check that no additional GLB appears. The three copies still submit geometry for rendering. At 26,752 triangles per chair that is 80,256 triangles for a full pass with all meshes visible. For long rows, benchmark instancing before extending this pattern.

The [Horrd model manifest](https://horrd.com/models/models.json) lists dimensions, triangle counts and file digests for other props. The example uses an AI-assisted Horrd model released under CC0. The repository's MIT license covers the example code.

## Rebuild the public demo

From this directory, run `node build-demo.mjs` after installing dependencies. This builds the opt-in version under `docs/react-three-fiber/`. The build skips the local model and includes software license notices. Review old hashed bundles before publishing an update.
