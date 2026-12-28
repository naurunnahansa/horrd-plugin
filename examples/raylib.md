# Why a GLB can load in raylib 6.2 and still lose textures

Start with a [rocker switch](https://horrd.com/asset/universal-home-221-collection2-cc0) and a [basket dolly](https://horrd.com/asset/universal-city-h418-basket-dolly-cc0). Both produced geometry in the official raylib 6.2 macOS build. Only the dolly triggered image warnings. Its GLB embeds two JPEGs. The [raylib 6.2 configuration](https://github.com/raysan5/raylib/blob/02566453880e06bec97f5b8160fa6fe1e98397ca/src/config.h#L238-L240) disables JPEG decoding by default.

## Results on Apple Silicon

I tested all 39 [CC0 GLBs under 2 MB](https://horrd.com/models/small-glb/) from the [collection manifest](https://horrd.com/models/small-glb/models.json) at revision `28f36a311796e6c3350047f5236c12e4c0ed309d9add26e5ee413b6a9cb7849a`. The test used the C API with a hidden window and a 256 × 256 render target.

| raylib 6.2 build | Valid models with visible pixels | Files with image warnings |
| --- | ---: | ---: |
| Official macOS release | 39 | 7 |
| Compiled from source, defaults | 39 | 7 |
| Same source with JPEG support | 39 | 0 |

All seven affected files contained JPEGs. The default build logged 31 pairs of image warnings across 19 embedded JPEGs. A warning pair does not necessarily represent a distinct image. The seven files were the wall soap dispenser, glass speed gate, folding delivery crate, dog waste station, chilled island case, basket dolly and shop lightbox.

[See individual counts, file sizes, SHA-256 hashes and asset links](raylib.csv). The triangle totals matched [PlayCanvas scene counts](playcanvas.csv) for all 39 models. Each model had matching bounds and geometry counts across the two source builds.

## Reproduce with two local files

Download the two GLBs linked above and save them as `switch.glb` and `dolly.glb` next to [check-raylib.c](check-raylib.c). The following macOS commands require Git, CMake, Clang and a graphical session. The window is hidden. No models are uploaded.

```sh
git clone --branch 6.2 --depth 1 https://github.com/raysan5/raylib.git source
cmake -S source -B control -DBUILD_EXAMPLES=OFF -DCMAKE_BUILD_TYPE=Release
cmake -S source -B jpeg -DBUILD_EXAMPLES=OFF -DCMAKE_BUILD_TYPE=Release \
  -DCMAKE_C_FLAGS=-DSUPPORT_FILEFORMAT_JPG=1
for build in control jpeg; do
  cmake --build "$build" --parallel 4
  clang -std=c11 -Isource/src check-raylib.c "$build/raylib/libraylib.a" \
    -framework QuartzCore -framework Cocoa -framework IOKit \
    -framework CoreVideo -framework OpenGL -o "check-$build"
  "./check-$build" switch.glb dolly.glb > "$build.tsv" 2> "$build.log"
done
```

The flag applies when compiling **raylib itself**. If your project uses a language binding, check which library it links.

Read the warning logs even when the process exits successfully. The checker counts mesh triangles and pixels with nonzero alpha. Those checks establish that geometry drew. They cannot verify the appearance of every texture, lighting, transparency or material. Compare the result with the asset preview before using it in a scene.

## Load GLB models in Odin with vendor:raylib

The [Odin checker](check-raylib.odin) uses the same camera and offscreen render target as the C example. I ran it with the [Odin dev-2026-12a macOS arm64 release](https://github.com/odin-lang/Odin/releases/tag/dev-2026-12a), which reports compiler revision `0cb00f8` and bundles raylib 6.2. Run these commands in a clean working directory containing the Odin checker and the two GLBs above.

```sh
odin build check-raylib.odin -file -out:odin-check
./odin-check switch.glb dolly.glb
```

Look for a switch with 3 meshes and 10,056 triangles and a dolly with 57 meshes and 49,656 triangles. In my run, four warning lines appeared alongside the dolly output. The default logger writes warnings to standard output, so keep them separate when reading the tabular results.

### Use a JPEG-enabled static library on macOS

Build the `jpeg` directory from the CMake example above, including the build step. Use a project-local copy of the bindings so the installed compiler and other projects keep their original libraries. Match the raylib version and CPU architecture to the bindings. These commands use the file layout of the tested macOS release.

```sh
mkdir -p raylib_jpeg/macos
cp "$(odin root)/vendor/raylib/"*.odin raylib_jpeg/
cp jpeg/raylib/libraylib.a raylib_jpeg/macos/
sed 's|"vendor:raylib"|"raylib_jpeg"|' check-raylib.odin > check-jpeg.odin
odin build check-jpeg.odin -file -out:odin-jpeg
./odin-jpeg switch.glb dolly.glb
```

Across all 39 GLBs the bundled library emitted the same 31 pairs of image warnings as the default C build. The JPEG-enabled library emitted none. Both Odin runs matched the corresponding C results for mesh count, triangle count and visible pixel count on this machine. Pixel counts can vary by GPU. Only the geometry and warning checks were automated.
