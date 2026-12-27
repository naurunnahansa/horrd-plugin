# Import the same CC0 kitchen model in Blender, Godot and Unity

Use the [Horrd induction hob](https://horrd.com/asset/universal-home-326-collection7-cc0) to check scale when moving a kitchen scene between editors. The flat glass surface makes a unit mismatch easy to spot. In a top view it should occupy a rectangle **590 mm wide and 520 mm deep**. Its full height is 60 mm. A centered hob leaves 40 mm of counter visible at the front and back of a 600 mm deep virtual worktop.

This example uses the first-party GLB from an AI-assisted Blender design. The dimensions describe the mesh bounds. For the original project, open the source ZIP option on the listing.

## Gas or induction for a kitchen scene?

For a scene budget of 80,000 triangles, the induction cooktop and wall hood fit together with 228 triangles to spare. The gas hob alone exceeds that limit. Both cooktops are 590 mm wide, so you can swap them without changing the horizontal framing.

| Catalog name | Width × depth × height (mm) | Triangles | GLB bytes |
|---|---|---:|---:|
| [Induction hob](https://horrd.com/asset/universal-home-326-collection7-cc0) | 590 × 520 × 60 | 49,788 | 6,068,332 |
| [Gas cooktop](https://horrd.com/asset/universal-home-327-collection7-cc0) | 590 × 510 × 100 | 91,324 | 11,072,920 |
| [Wall hood](https://horrd.com/asset/universal-home-331-collection7-cc0) | 900 × 500 × 812 | 29,984 | 3,676,108 |

For a centered overhead shot on a 600 mm deep virtual counter, leave 45 mm visible at each edge for gas or 40 mm for induction. Centering the 900 mm extractor hood over either model gives 155 mm of overhang per side in front view.

Search for **wall hood** to get the extractor itself. The **range hood surround** is the cabinet trim. For a file size limit, the induction model and hood total 9,744,440 bytes across two GLBs. GPU memory use depends on how the engine handles the textures.

## Check the model before downloading

Try this with the [hosted MCP server](https://horrd.com/developers/#connect-mcp).

> Search Horrd for “induction hob” using provider horrd and kind Model. Show the original page, license, file size and dimensions. Stop before downloading anything.

The [REST search](https://horrd.com/v1/assets?provider=horrd&kind=Model&q=induction%20hob) and [asset metadata](https://horrd.com/v1/assets/universal-home-326-collection7-cc0) work without an API key. To inspect the record from a shell with curl and jq, run

```sh
curl -fsS https://horrd.com/v1/assets/universal-home-326-collection7-cc0 |
  jq '{id, provider, license, description, bytes: .files.GLB.bytes, sha256: .files.GLB.sha256}'
```

The record checked on 27 December 2026 had ID `universal-home-326-collection7-cc0`, license `CC0-1.0`, 49,788 triangles and a 6,068,332-byte GLB. Check the current metadata before using a cached file. Compare its SHA-256 with the GLB field before conversion. File downloads share a [daily quota](https://horrd.com/v1/quota).

## Choose one import route

You can download the GLB directly from the listing and use your editor’s glTF importer. For agent control, the examples below use community contributions from Horrd. The linked pull requests were open when checked on 27 December 2026. Use the linked revisions for testing in a clean project. Review the code before installing it. The hosted Horrd MCP server handles asset lookup. Each editor integration provides its own import tools.

### Blender

- [MCP for Blender](https://github.com/naurunnahansa/mcp-for-blender/tree/3cbe51f663ca599ab4027b4c07a9a10bd3ce1aaf) · [PR #492](https://github.com/ahujasid/mcp-for-blender/pull/492). Use the matching add-on and server. Enable **Horrd (CC0)** in the sidebar. Call `search_assets` with `{"source":"horrd","query":"induction hob"}`. After confirming the ID, call `import_asset` with `{"source":"horrd","id":"universal-home-326-collection7-cc0"}`.
- [Blender Agent Bridge](https://github.com/naurunnahansa/blender-agent-bridge/tree/7b8c4758f4f20c9fceb8785526bb121f03af2570) · [PR #19](https://github.com/CallMeJones/blender-agent-bridge/pull/19). Enable online access for the matching extension and runtime. Search with `search_horrd_models`. Pass `{"provider":"horrd","asset_id":"universal-home-326-collection7-cc0"}` to `start_external_asset_download`. Poll `get_external_asset_job_status`, then use the completed download job ID as `source_job_id` for `start_external_asset_import_job`. Check the preview before committing or reverting.

### Godot

[Godot MCP revision](https://github.com/naurunnahansa/godot-mcp/tree/14377437f2674523c730fcce2d804f02a884591a) · [PR #150](https://github.com/Coding-Solo/godot-mcp/pull/150). Build the linked revision, set `GODOT_MCP_HORRD=1` in the server environment and restart it. Call `search_horrd_models` with `{"query":"induction hob"}`. After selecting the result, call `import_horrd_model` with the following arguments, replacing the example path with your local project directory.

```json
{"projectPath":"/absolute/path/to/project","id":"universal-home-326-collection7-cc0"}
```

Refocus the Godot editor to import the new GLB, then drag it into the scene.

### Unity

[MCP for Unity custom tool](https://github.com/naurunnahansa/unity-mcp/tree/375740410dc11c9306489b1485aec5a22da02b46/CustomTools/Horrd) · [PR #1557](https://github.com/CoplayDev/unity-mcp/pull/1557). Install MCP for Unity and `com.unity.cloud.gltfast`. Copy `HorrdModels.cs` into `Assets/Editor/`, wait for compilation and reconnect the client. Run the search first. Use the second command only after checking the returned ID.

```sh
unity-mcp editor custom-tool "horrd_models" --params '{"action":"search","query":"induction hob"}'
unity-mcp --timeout 180 editor custom-tool "horrd_models" --params '{"action":"import","id":"universal-home-326-collection7-cc0"}'
```

### Other workflows

- [DCC-MCP provider](https://github.com/naurunnahansa/dcc-asset-horrd) · [Catalog draft #92](https://github.com/dcc-mcp/marketplace/pull/92). Use the provider’s own catalog. Run `search_horrd_models` and `get_horrd_model` before `download_horrd_model`. Pass the returned descriptor to a GLB-capable host adapter to place the model.
- [BowerBot skill v0.1.0](https://github.com/naurunnahansa/bowerbot-skill-horrd/tree/v0.1.0). Use `horrd__search`, then `horrd__download` with the selected `model_id`. This route uses local Blender to convert the GLB to static USDZ before placement.

## Verify the result

Measure the entire object in world space, including child meshes. Compare the longest edge to 0.59 m. If it measures 590 m, inspect the import scale and the parent transform for a factor of 1,000. If the top surface faces sideways, inspect the up-axis conversion. For a second test, choose another appliance from [Horrd’s kitchen collection](https://horrd.com/models/kitchen/).
