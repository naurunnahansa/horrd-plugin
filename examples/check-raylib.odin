package main

import "core:fmt"
import "core:os"
import "core:strings"
import rl "vendor:raylib"

check :: proc(frame: rl.RenderTexture2D, path: string) -> bool {
    file := strings.clone_to_cstring(path)
    defer delete(file)
    model := rl.LoadModel(file)
    defer rl.UnloadModel(model)
    if !rl.IsModelValid(model) {
        fmt.eprintln("Invalid model", path)
        return false
    }

    triangles: i64
    for i in 0..<model.meshCount {
        triangles += i64(model.meshes[i].triangleCount)
    }
    box := rl.GetModelBoundingBox(model)
    center := (box.min + box.max) * 0.5
    size := rl.Vector3Length(box.max - box.min)
    if !(size > 0) { return false }
    camera := rl.Camera3D{
        position = center + rl.Vector3{size, size, size},
        target = center,
        up = {0, 1, 0},
        fovy = size * 1.1,
        projection = .ORTHOGRAPHIC,
    }
    rl.BeginTextureMode(frame)
    rl.ClearBackground(rl.BLANK)
    rl.BeginMode3D(camera)
    rl.DrawModel(model, {}, 1, rl.WHITE)
    rl.EndMode3D()
    rl.EndTextureMode()

    image := rl.LoadImageFromTexture(frame.texture)
    if !rl.IsImageValid(image) { return false }
    defer rl.UnloadImage(image)
    data := rl.LoadImageColors(image)
    if data == nil { return false }
    defer rl.UnloadImageColors(data)
    visible := 0
    for i in 0..<image.width * image.height {
        if data[i].a > 0 { visible += 1 }
    }
    fmt.printf("%s\t%d\t%d\t%d\n", path, model.meshCount, triangles, visible)
    return triangles > 0 && visible > 0
}

main :: proc() {
    if len(os.args) < 2 {
        fmt.eprintln("Usage: check-raylib file.glb [more.glb ...]")
        os.exit(2)
    }
    rl.SetTraceLogLevel(.WARNING)
    rl.SetConfigFlags({.WINDOW_HIDDEN})
    rl.InitWindow(256, 256, "GLB check")
    if !rl.IsWindowReady() { os.exit(2) }
    frame := rl.LoadRenderTexture(256, 256)
    if !rl.IsRenderTextureValid(frame) {
        rl.CloseWindow()
        os.exit(2)
    }
    failed := false
    fmt.println("file\tmeshes\ttriangles\tpixels")
    for path in os.args[1:] {
        if !check(frame, path) { failed = true }
    }
    rl.UnloadRenderTexture(frame)
    rl.CloseWindow()
    if failed { os.exit(1) }
}
