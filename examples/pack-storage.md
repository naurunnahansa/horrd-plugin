# How much disk space do free CC0 3D model packs need?

For 20 plants and 20 kitchen props in GLB format, download the [compact garden pack](https://horrd.com/models/garden/) and the [real-time cookware pack](https://horrd.com/packs/cc0-cookware/). Together they fit a 200 MB download cap. Allow more room to unzip them.

| What you keep | Bytes |
| --- | ---: |
| Both ZIPs | 190,664,918 |
| Extracted files only | 228,695,594 |
| ZIPs and extracted files together | 419,360,512 |

For a 200 MB limit on extracted files, the compact garden pack leaves 51,517,219 bytes. Pick individual GLBs from the cookware page to use the remaining space.

## Download and extracted sizes for seven Horrd editions

Each row covers 20 models. GLB editions contain separate files. Each Blender edition has a single .blend file for the collection. Choose one edition per collection to avoid duplicates.

| Free CC0 collection | Format | ZIP bytes | Extracted bytes |
| --- | --- | ---: | ---: |
| [Garden plants](https://horrd.com/models/garden/) | Compact GLB | 122,290,233 | 148,482,781 |
| Garden plants | Detail GLB | 243,027,897 | 298,063,239 |
| Garden plants | Blender | 120,413,041 | 120,608,412 |
| [Chairs](https://horrd.com/packs/cc0-chairs/) | GLB | 206,785,203 | 247,190,875 |
| [Cookware](https://horrd.com/packs/cc0-cookware/) | Real-time GLB | 68,374,685 | 80,212,813 |
| Cookware | Detail GLB | 85,811,478 | 112,418,418 |
| Cookware | Blender | 94,169,412 | 95,170,690 |

The Blender cookware pack is v1.1.0. The other six are v1.0.0. All seven matched the SHA-256 checksums in the [Horrd pack manifest](https://horrd.com/packs/packs.json). Extracted sizes include previews, licenses and other files. One MB means 1,000,000 bytes. Allow extra space for filesystem allocation, temporary files and editor imports. RAM and GPU usage depend on how the engine loads the scene.

## Check your local ZIPs with Python 3

Save [pack_storage.py](pack_storage.py) beside your downloads and run this command from that folder.

```sh
python3 pack_storage.py horrd-garden-compact.zip horrd-cookware-realtime.zip
```

The script reads the file sizes declared in each ZIP directory. It runs offline and writes no files. Use trusted archives and check their hashes separately. This estimate assumes every entry is extracted to a distinct path.
