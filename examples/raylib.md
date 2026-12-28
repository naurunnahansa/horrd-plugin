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

The flag applies when compiling **raylib itself**. If your project uses a language binding, check which library it links. This test did not exercise Odin bindings.

Read the warning logs even when the process exits successfully. The checker counts mesh triangles and pixels with nonzero alpha. Those checks establish that geometry drew. They cannot verify the appearance of every texture, lighting, transparency or material. Compare the result with the asset preview before using it in a scene.
