# Search Horrd CC0 models with the three-ws-assets CLI

Use a local copy of [Horrd’s GLB catalog](https://horrd.com/models/) with the existing `--api` option in [@three-ws/assets](https://github.com/nirholas/three-ws-assets). This independent example runs on Node 22 or newer with no dependencies. You can inspect file sizes, licenses and model pages before requesting any GLB.

## Start the catalog

From the root of this repository, save the manifest in a new directory. The adapter listens only on 127.0.0.1. Search terms stay on your computer.

```sh
mkdir horrd-demo
curl --fail --location https://horrd.com/models/models.json -o horrd-demo/models.json
node examples/three-ws-catalog.mjs horrd-demo/models.json
```

Stop it with Ctrl+C. To work with a smaller selection, use the [under 2 MB manifest](https://horrd.com/models/small-glb/models.json) instead. Restart with a fresh manifest for catalog updates.

## Find and inspect a prop

In another terminal, from the same repository root, use the CLI revision tested here. The commands below use a POSIX shell. Review the third-party source before running it.

```sh
cd horrd-demo
git clone https://github.com/nirholas/three-ws-assets.git cli
git -C cli checkout 7bb12c093c53f80fb7331407655e0981cd7d1556
export THREE_WS_API=http://127.0.0.1:49382
node cli/src/cli.js search rocker switch --kind object --json
node cli/src/cli.js show object:universal-home-221-collection2-cc0
```

The [rocker switch](https://horrd.com/asset/universal-home-221-collection2-cc0) was 361,884 bytes in the tested snapshot. Search requires all words across name, group and category. Use the returned `category` and `tags` values with `--category` and `--tag`. This adapter covers static objects only. It omits partner libraries, characters and animation searches.

## Optional download

`add` downloads from Horrd and uses your [daily allowance](https://horrd.com/v1/quota). The CLI writes a GLB under your project and prints a snippet. Run from the demo directory with the environment variable still set.

```sh
mkdir -p public
node cli/src/cli.js add object:universal-home-221-collection2-cc0 --framework three
unset THREE_WS_API
```

Serve the public directory at the site root. Use the snippet in an ES module with Three.js installed and a scene already created. For a registered web component, choose `--framework model-viewer`. The CLI does not verify the digest automatically. Compare the saved file’s SHA-256 with the search result before importing it.

## Reproduce the checks

From the Horrd repository root, run `node --test examples/three-ws-catalog.test.mjs`. We also tested the unmodified CLI against 1,380 Horrd records. The file-writing test replayed a cached GLB and verified both snippet formats and the output hash. Live GLB delivery was outside that test.
