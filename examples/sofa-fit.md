# Which free sofa GLBs fit a 2 m by 1 m space?

[Try the living room calculator](https://naurunnahansa.github.io/horrd-plugin/living-room/) to add a coffee table and compare the combined footprint.

For a 2,000 × 1,000 mm footprint and a 15 MB file limit, the **[channel upholstered loveseat](https://horrd.com/asset/universal-home-149-textiles-cc0)** is the only match in this set. Center it against the wall to leave 299.5 mm on either side. The model uses 806 mm of depth, leaving 194 mm in front within the rectangle.

Two small changes give different options.

- **Allow another 21 mm of depth.** The [low floor sofa](https://horrd.com/asset/universal-home-576-collection19-cc0) fits and saves 6,279,704 bytes compared with the loveseat. Its mesh has more than twice as many triangles.
- **Keep the footprint and raise the file limit to 17 MB.** The [oat linen two seat sofa](https://horrd.com/asset/universal-home-141-textiles-cc0) fits with 59 mm of depth left. The outdoor teak model is still 229,156 bytes over budget.

## Compare 16 CC0 sofas, sectionals and sofa beds

Each name opens the model page on Horrd. Dimensions are the upright bounding box in the supplied pose, with no rotation. Allow separate space for walkways. File size is the GLB alone, with 1 MB equal to 1,000,000 bytes.

| Model | Width (mm) | Depth (mm) | Height (mm) | GLB bytes | Stored triangles |
| --- | ---: | ---: | ---: | ---: | ---: |
| [Low floor sofa](https://horrd.com/asset/universal-home-576-collection19-cc0) | 1,843 | 1,021 | 843 | 6,654,700 | 139,224 |
| [Tuxedo sofa](https://horrd.com/asset/universal-home-566-collection19-cc0) | 2,224 | 888 | 733 | 8,534,916 | 113,696 |
| [Single sofa bed](https://horrd.com/asset/universal-home-577-collection19-cc0) | 1,214 | 1,626 | 913 | 9,715,520 | 151,148 |
| [Low green velvet three seat sofa](https://horrd.com/asset/universal-home-142-textiles-cc0) | 2,459 | 973 | 891 | 12,714,472 | 125,852 |
| [Channel upholstered loveseat](https://horrd.com/asset/universal-home-149-textiles-cc0) | 1,401 | 806 | 843 | 12,934,404 | 59,978 |
| [Slipcovered sofa](https://horrd.com/asset/universal-home-568-collection19-cc0) | 2,427 | 1,110 | 1,021 | 13,435,480 | 138,908 |
| [Rust modular corner sofa unit](https://horrd.com/asset/universal-home-146-textiles-cc0) | 1,065 | 1,065 | 751 | 13,783,192 | 103,952 |
| [Reclining sofa](https://horrd.com/asset/universal-home-569-collection19-cc0) | 1,791 | 1,542 | 1,142 | 14,734,496 | 116,544 |
| [Curved cream boucle sofa](https://horrd.com/asset/universal-home-144-textiles-cc0) | 2,233 | 1,154 | 858 | 14,931,340 | 120,376 |
| [L shape gray sectional](https://horrd.com/asset/universal-home-145-textiles-cc0) | 2,558 | 1,708 | 886 | 15,707,564 | 105,452 |
| [Pillow back couch](https://horrd.com/asset/universal-home-575-collection19-cc0) | 2,249 | 964 | 880 | 16,140,388 | 168,184 |
| [Oat linen two seat sofa](https://horrd.com/asset/universal-home-141-textiles-cc0) | 1,668 | 941 | 856 | 16,802,556 | 176,040 |
| [Outdoor teak slatted sofa with cushions](https://horrd.com/asset/universal-home-150-textiles-cc0) | 1,760 | 882 | 841 | 17,229,156 | 109,252 |
| [Cognac leather button tufted sofa](https://horrd.com/asset/universal-home-143-textiles-cc0) | 2,054 | 908 | 914 | 17,607,780 | 148,110 |
| [Camelback sofa](https://horrd.com/asset/universal-home-567-collection19-cc0) | 2,352 | 895 | 1,024 | 18,148,472 | 166,504 |
| [Sleeper sofa](https://horrd.com/asset/universal-home-564-collection19-cc0) | 1,924 | 2,024 | 1,021 | 19,546,132 | 183,752 |

## Test your own space

Run [sofa_fit.py](sofa_fit.py) from the repository root with Python 3.9 or newer. Pass width and depth in millimetres, then maximum bytes. Each limit includes equality.

```sh
python3 examples/sofa_fit.py 2000 1000 15000000
python3 examples/sofa_fit.py 2000 1021 15000000
```

The script reads the [public model manifest](https://horrd.com/models/models.json) without fetching any GLBs. Add `--catalog models.json` to use a local copy. The table uses revision `d7fe3169` from December 28, 2026. For a top-down comparison with a coffee table, open the [living room planner](https://horrd.com/models/living-room/).
