# Free CC0 dental clinic props for a Blender or game scene

[Try the dental clinic calculator](https://naurunnahansa.github.io/horrd-plugin/) to compare five models, change quantities and export a CSV with the CC0 source pages. Reusing a GLB adds triangles for each visible copy while counting the download once.

Start with the dental chair. The chair has the most triangles in the four-prop set, but the rolling stool needs more than twice as many bytes. Check both limits before choosing what to put in the foreground.

These are individual models for a scene you assemble. Each link opens a preview with dimensions, a GLB download and editable source files.

| Model | GLB bytes | Triangles |
| --- | ---: | ---: |
| [Dental chair](https://horrd.com/asset/universal-city-h104-dental-chair-cc0) | 3,522,792 | 49,292 |
| [Rolling stool](https://horrd.com/asset/universal-city-h094-rolling-stool-cc0) | 8,947,004 | 47,920 |
| [Three-tier service cart](https://horrd.com/asset/universal-city-h003-three-tier-service-cart-cc0) | 5,853,860 | 43,276 |
| [Wall soap dispenser](https://horrd.com/asset/universal-city-h006-wall-soap-dispenser-cc0) | 1,836,920 | 38,236 |
| **Four props** | **20,160,576** | **178,724** |
| [Optional patient monitor](https://horrd.com/asset/universal-city-h105-patient-monitor-cc0) | 7,250,992 | 44,482 |
| **Five props** | **27,411,568** | **223,206** |

## What if the monitor needs to be visible?

With a 21 MB download limit and 180,000 triangles, the four props leave 839,424 bytes and 1,276 triangles. Swap the stool for the monitor and the new set fits at **18,464,564 bytes and 175,286 triangles**. Keeping all five exceeds both limits.

These figures count one copy of each GLB and one visible instance of each model. They exclude the room itself. Download size does not predict GPU memory or frame rate.

## Reproduce the comparison

Run [clinic_props.py](clinic_props.py) with Python 3.9 or newer from the repository root. The default run reads only the [public model dataset](https://horrd.com/models/data/). No packages, API keys or model downloads are needed.

```sh
python3 examples/clinic_props.py
python3 examples/clinic_props.py --monitor
python3 examples/clinic_props.py --monitor --max-bytes 28000000 --max-triangles 225000
```

To work offline, save the [CSV](https://horrd.com/models/models.csv) and append `--csv models.csv` to any command. The result includes model IDs, source pages, expected GLB hashes and the remaining budget. A negative balance means the selection exceeds that limit. The script checks the catalog records and leaves file verification to the downloader.

## Try it with an agent

> Use the Horrd model CSV to compare the dental chair, rolling stool, three-tier service cart and wall soap dispenser. Keep the chair and try replacing the stool with a patient monitor. Show both totals, identify which set fits 21,000,000 bytes and 180,000 triangles, and link the selected CC0 records. Wait for my choice before downloading.

Measurements came from the December 27, 2026 catalog. Recheck the current records before relying on these totals. The five models are CC0. This example was prepared with AI assistance.
