# Free vintage camera 3D models for a 20 MB scene

For a camera shop window, start with the **Ensign Midget 55, Primar Reflex and Sport**. Their three GLBs total **17,759,744 bytes**. If you want the twin lenses of the Start I in the foreground, swap it in for the Sport. That costs just 94,976 extra bytes.

The four smallest files together need 25,753,620 bytes. To fill a wider display on a 20 MB budget, reuse instances of the three models and vary their angles. Count each shared file once if your loader caches it. Leave room for the rest of the scene.

## Eight CC0 camera scans from Virtual Museums of Małopolska

Open a camera name for the Horrd preview, GLB and source link. Use the museum record to check the object history. The digitization credits belong to the Regional Digitalisation Lab at the Małopolska Institute of Culture in Kraków.

| Model | GLB bytes | Museum |
|---|---:|---|
| [Ensign Midget 55 miniature camera](https://horrd.com/asset/other-vmm-6b166fb7157f) | 2,561,008 | [Record 452](https://muzea.malopolska.pl/en/objects-list/452) |
| [Primar Reflex camera](https://horrd.com/asset/other-vmm-e35de635cce9) | 7,299,836 | [Record 451](https://muzea.malopolska.pl/en/objects-list/451) |
| [Sport Film Camera](https://horrd.com/asset/other-vmm-6f8226bfe144) | 7,898,900 | [Record 950](https://muzea.malopolska.pl/en/objects-list/950) |
| [Start I twin-lens camera](https://horrd.com/asset/other-vmm-c9790f1ecdd8) | 7,993,876 | [Record 944](https://muzea.malopolska.pl/en/objects-list/944) |
| [Zefir film camera with Domiplan lens](https://horrd.com/asset/other-vmm-aaa4c58c0716) | 14,947,664 | [Record 945](https://muzea.malopolska.pl/en/objects-list/945) |
| [Kodak Junior A Folding Camera](https://horrd.com/asset/other-vmm-eb589cee03fe) | 23,777,828 | [Record 2797](https://muzea.malopolska.pl/en/objects-list/2797) |
| [Zenit 6 film camera](https://horrd.com/asset/other-vmm-05549f8b2c57) | 27,618,512 | [Record 952](https://muzea.malopolska.pl/en/objects-list/952) |
| [Wooden Stereoscopic Camera](https://horrd.com/asset/other-vmm-25debf2db6c3) | 32,581,348 | [Record 2798](https://muzea.malopolska.pl/en/objects-list/2798) |

Horrd labels these scans CC0-1.0. Scene scale is estimated. Check dimensions before fitting a camera into a case. The byte counts cover the GLB files alone. Decoded textures and geometry can use more memory.

## Choose a different centerpiece

Run the [offline calculator](../examples/cameras.py) from the repository root with Python 3. It uses this [catalog snapshot](cameras.json) and downloads nothing.

```sh
python3 examples/cameras.py 20000000
python3 examples/cameras.py 20000000 --include "Start I"
```

The calculator reserves your required model first, then adds the smallest remaining files until the next one would exceed the budget. This maximizes the number of distinct cameras when every additional model counts equally.

## Refresh the shortlist with an agent

> Search Horrd for vintage camera scans from Virtual Museums of Małopolska. Include the Start I and fit as many distinct CC0 models as possible in 20,000,000 GLB bytes. Return the page links, exact byte total and remaining allowance. Use metadata only.

Call `search_assets` with `{"query":"vintage camera","provider":"other","kind":"Model","limit":20}` or open the [live catalog query](https://horrd.com/v1/assets?q=vintage%20camera&kind=Model&provider=other&limit=20). Follow any next offset with the same revision. Check source, license and GLB bytes with `get_asset` for each ID. The table uses revision `7310b7f5` and future results may differ.
