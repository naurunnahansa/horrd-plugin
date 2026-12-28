// Usage: check-raylib path/to/model.glb [...]
// Tab-separated output. A nonzero exit means at least one smoke check failed.
#include "raylib.h"
#include <math.h>
#include <stdio.h>
#include <stdarg.h>

static int warnings;
static void log_message(int level, const char *message, va_list args) {
    if (level >= LOG_WARNING) {
        warnings++;
        vfprintf(stderr, message, args);
        fputc('\n', stderr);
    }
}

int main(int argc, char **argv) {
    if (argc < 2) return 2;
    SetTraceLogCallback(log_message);
    SetTraceLogLevel(LOG_WARNING);
    SetConfigFlags(FLAG_WINDOW_HIDDEN);
    InitWindow(256, 256, "GLB check");
    if (!IsWindowReady()) return 2;
    RenderTexture2D frame = LoadRenderTexture(256, 256);
    if (!IsRenderTextureValid(frame)) { CloseWindow(); return 2; }
    int failures = 0;
    puts("file\tvalid\tmeshes\ttriangles\twidth\theight\tdepth\tpixels\twarnings");
    for (int a = 1; a < argc; a++) {
        warnings = 0;
        Model model = LoadModel(argv[a]);
        int valid = IsModelValid(model);
        long long triangles = 0;
        int pixels = 0;
        float w = 0, h = 0, d = 0;
        if (valid) {
            for (int i = 0; i < model.meshCount; i++) triangles += model.meshes[i].triangleCount;
            BoundingBox box = GetModelBoundingBox(model);
            w = box.max.x - box.min.x;
            h = box.max.y - box.min.y;
            d = box.max.z - box.min.z;
            float size = sqrtf(w*w + h*h + d*d);
            Vector3 center = {box.min.x+w/2, box.min.y+h/2, box.min.z+d/2};
            if (size > 0 && isfinite(size)) {
                Vector3 eye = {center.x+size, center.y+size, center.z+size};
                Camera3D cam = {eye, center, {0,1,0}, size*1.1f, CAMERA_ORTHOGRAPHIC};
                BeginTextureMode(frame);
                ClearBackground(BLANK);
                BeginMode3D(cam);
                DrawModel(model, (Vector3){0}, 1, WHITE);
                EndMode3D();
                EndTextureMode();
                Image image = LoadImageFromTexture(frame.texture);
                if (IsImageValid(image)) {
                    Color *data = LoadImageColors(image);
                    if (data) {
                        for (int j = 0; j < image.width*image.height; j++) pixels += data[j].a > 0;
                        UnloadImageColors(data);
                    }
                    UnloadImage(image);
                }
            }
        }
        printf("%s\t%d\t%d\t%lld\t%.6f\t%.6f\t%.6f\t%d\t%d\n",argv[a],valid,model.meshCount,triangles,w,h,d,pixels,warnings);
        if (!valid || triangles <= 0 || !pixels) failures++;
        UnloadModel(model);
    }
    UnloadRenderTexture(frame);
    CloseWindow();
    return failures ? 1 : 0;
}
