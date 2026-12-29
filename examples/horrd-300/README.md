# Find the Blender source for a renamed Horrd 300 GLB

If your project contains `switch.glb` and you need the editable Blender file, the name alone may tell you little. This tool identifies unchanged files from [Horrd 300 on itch.io](https://horrd.itch.io/horrd-300). It checks the bytes against the four release volumes. It never sends a model, filename or fingerprint to a server.

[Open the browser tool](https://naurunnahansa.github.io/horrd-plugin/source-finder/) or [download both tools](https://github.com/naurunnahansa/horrd-plugin/releases/download/horrd-300-finder-v1.0.0/horrd-300-source-finder.zip). No account or additional packages are needed.

## Match one file

1. Pick a GLB or drop it onto the page. For offline use, extract the tools ZIP and open `source-finder.html` in a recent browser.
2. An exact match gives you the name, original ZIP and folder. Open the linked model page.
3. Choose **Source ZIP** to get the editable files. The website applies its normal download allowance. Checking your file here uses none.

For example, the [three-button keypad](https://horrd.com/asset/universal-home-223-collection2-cc0) is a 1,058,100-byte model from volume 03. Renaming it to `switch.glb` still finds the same model. Its path in the original ZIP is shown below.

```text
Horrd-300-03-office-leisure-tech/electrical-fittings/universal-home-223-collection2-cc0.glb
```

## Check a folder or a complete volume

Run these commands in the extracted tool directory with Python 3.9 or later. Keep `manifest.json` beside `find_source.py`. On Windows the Python launcher is often `py`. Replace example paths with your files.

```sh
python3 find_source.py switch.glb
python3 find_source.py Horrd-300-03-office-leisure-tech.zip
python3 find_source.py --json switch.glb shelf.glb > matches.json
```

In a shell that expands wildcards, pass `models/*.glb` to check a folder. The Python tool reads ordinary files in 1 MiB chunks. It checks the complete archive as a single file, without unpacking it. The optional JSON output contains local basenames, sizes and lookup results. Review it before sharing.

| Status | Meaning |
| --- | --- |
| `exact_model` | Original GLB. The record contains the model ID, name, source page, category and archive member. |
| `exact_volume` | Original ZIP. The record gives the volume filename and model count. |
| `unmatched` | No exact match in this edition. A changed ZIP can still contain individual matching GLBs. |
| `error` | A regular file was missing or unreadable. |

The exit code is 0 when everything matches, 1 for an unmatched input and 2 for a read or usage error. Errors take precedence. The tool does not open links automatically.

## What the result means

Each match requires the exact file length and SHA-256 digest of a release file. This detects renamed copies. Re-exporting a model, replacing a texture or compressing a mesh usually changes its fingerprint. A missing match says nothing about the file's license or origin. For other editions, try [Horrd’s model directory](https://horrd.com/models/).

Horrd created these 300 models with an AI-assisted Blender workflow and released them under [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/). The utilities use the repository’s MIT license. The package contains a small example preview, metadata and tools. Get the models separately from itch.io.
