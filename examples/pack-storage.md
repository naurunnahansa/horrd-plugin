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

## How much image data repeats across GLB files?

Across [Horrd 300](https://horrd.itch.io/horrd-300), **22.68% of the raw GLB bytes** come from identical images embedded in more than one file, counting only the extra copies. A single 4,563,482-byte image appears in 45 models across all four volumes. The 44 extra copies add up to 200,793,208 bytes.

| Horrd 300 volume | GLBs | Repeated image bytes across files | Share of GLB bytes |
| --- | ---: | ---: | ---: |
| Furniture and interiors | 55 | 244,876,739 | 32.70% |
| Kitchen and food | 80 | 55,587,184 | 7.90% |
| Office, leisure and tech | 85 | 208,710,894 | 28.77% |
| Garden, bath and utility | 80 | 94,008,086 | 12.13% |
| All four together | 300 | 669,626,766 | 22.68% |

The four ZIPs contain 2,953,010,980 bytes of GLBs. Checking them together catches 66,443,863 more repeated bytes than checking each volume separately because some images appear in several volumes. All four archives and 300 models matched the [release manifest](horrd-300/manifest.json).

**Which models will ship together?** In the separate 20-chair pack, 30.64% of GLB bytes repeat across files. Both cookware editions and both garden editions showed zero cross-file repetition when checked individually. The [CSV](texture-reuse.csv) includes archive checksums and exact counts for all nine ZIPs.

For a scene that always loads the same chairs, check whether your importer already shares textures. Try sharing one matched image and compare the exported build size and render before changing more. For a single chair, keeping all images inside one GLB makes the file easy to move. You can [pick individual CC0 models](https://horrd.com/models/) and check just the ones you use.

### Check your own models offline

Save [texture_reuse.py](texture_reuse.py) beside your downloads. Run it with Python 3.9 or later. The first command compares the four ZIPs in a shell that expands wildcards, such as Bash or Zsh. You can also list each ZIP filename separated by a space. The second lists matching images and filenames in a folder of GLBs, largest repetition first.

```sh
python3 texture_reuse.py Horrd-300-*.zip
python3 texture_reuse.py --groups ./my-models
```

The script accepts individual GLBs, folders of GLBs and trusted ZIP files. It reads locally, leaves files unchanged and requires only the Python standard library. Pass ZIPs explicitly. It skips identical GLB copies even when filenames differ. Limits are 10,000 input GLBs, 10,000 entries per ZIP, 128 MiB per GLB, 16 MiB per JSON chunk and 6 GiB of GLB input in total.

### What the numbers mean

- Each image comes from a [glTF 2.0](https://registry.khronos.org/glTF/specs/2.0/glTF-2.0.html) image buffer view. The script compares the SHA-256 digest and length of the encoded bytes. It supports one embedded buffer and rejects URI images. Images that look alike can have different encodings.
- For an image in three distinct GLBs, two copies count toward `repeated_across_glbs_bytes`. We sum those extra bytes across all images and divide by the combined size of the distinct GLBs.
- Multiple references to the same byte range count once. Extra copies at separate offsets in the same file go into `repeated_within_glb_bytes` only. The 300 models contain another 12,882,131 bytes in that category.
- These figures measure the source files. ZIP compression, importer behavior, GPU memory use and frame rate require separate measurements.
