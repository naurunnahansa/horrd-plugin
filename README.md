# Horrd for Claude Code, ChatGPT and Codex

Find [free CC0 3D models](https://horrd.com/models/), editable Blender files and [PBR textures](https://horrd.com/assets/textures/) from your AI assistant. [Horrd](https://horrd.com/) runs a public [MCP server](https://horrd.com/developers/#connect-mcp). You need no API key or local server.

**Connect Horrd** · [Claude Code](#install-in-claude-code) · [ChatGPT](#chatgpt-and-portable-packages) · [Codex](#install-in-codex) · [Test the connection](#check-the-horrd-mcp-connection-without-downloading-assets)

**Use the catalog directly** · [Browse assets](https://horrd.com/assets/) · [Try the API](#search-for-free-cc0-3d-models-by-api-or-mcp) · [Compare CC0 packs](#choose-a-cc0-model-pack-for-blender-or-a-game) · [Data and limits](#data-and-limits)

## Which model collection should I use?

| What you need | Where to start |
| --- | --- |
| A GLB and the editable Blender source | [Horrd originals by room](https://horrd.com/models/). Check dimensions and triangle counts, then choose **GLB** or **Source ZIP** on the model page. No account required. |
| A specific artist, scan or asset library | [Partner models by source](https://horrd.com/assets/models/). Filter by creator or library, including Poly Haven and ambientCG. Available formats vary. |
| To ship a game or hand over editable files | [Commercial use and redistribution](https://horrd.com/cc0-models/). Check the model’s license and any materials you added separately. |

## Tools and examples

[Estimate GPU memory for PBR textures](https://naurunnahansa.github.io/horrd-plugin/texture-memory/). Compare 1K through 8K, change map formats and check a mipmapped material against a budget.

[Search the free 3D model API in JavaScript or Python](examples/check-glb.md). Check a GLB against a 2 MB limit without an API key or a file download.

[Choose a CC0 chair from eight numbered previews](examples/contact-sheet.md). Use curl and jq to find the matching model ID, check the license and verify a GLB download.

[Compare compact and full GLBs for 20 CC0 plants](https://naurunnahansa.github.io/horrd-plugin/plant-budget/). Check triangle and file limits for repeated plants and reproduce the five compact results from Game Assets MCP.

[Compare 80 sofa and coffee table layouts](https://naurunnahansa.github.io/horrd-plugin/living-room/). Change the gap, check both footprints and open either model on Horrd.

[Find 3D models by width, depth and height](https://naurunnahansa.github.io/horrd-plugin/model-fit/). Compare spare space after turning a model or [filter GLBs under 2 MB with at most 10,000 triangles](https://naurunnahansa.github.io/horrd-plugin/model-fit/#w=&d=&h=&q=&mb=1.999999&tris=10000).

[Estimate how wide a 3D model appears on screen](https://naurunnahansa.github.io/horrd-plugin/screen-size/) at different camera distances. Compare five free CC0 electronics props and set a pixel threshold for testing detail levels.

[Count triangles in your own GLB](https://naurunnahansa.github.io/horrd-plugin/glb-counter/) locally in the browser and compare the cost of reusing a mesh.

[Recover the original model page for a renamed Horrd 300 GLB](https://naurunnahansa.github.io/horrd-plugin/source-finder/). Check files offline or [verify a complete ZIP with Python](examples/horrd-300).

[Plan a scene with 126 CC0 models](https://naurunnahansa.github.io/horrd-plugin/scene-budget/). Start with a grocery aisle, café table or waiting room, adjust quantities and export a JSON list with Horrd model IDs, links, GLB bytes and triangle counts.

[Search Horrd from the three-ws-assets CLI](examples/three-ws-catalog.md) with a local CC0 catalog and generate Three.js or model-viewer snippets.

## Search for free CC0 3D models by API or MCP

For models made by Horrd, set `provider` to `horrd`. Omit it to include partner collections. The provider tells you where a model came from. Check the license and available formats separately.

This example uses curl and jq to print up to five chair models with a CC0 license, a GLB and an editable source archive. Open a result such as the [stackable guest chair](https://horrd.com/asset/universal-city-h002-stackable-guest-chair-cc0) to inspect its preview before downloading. Replace `chair` with another search term to explore the catalog.

```sh
curl -fsSG https://horrd.com/v1/assets --data-urlencode 'q=chair' \
  -d 'kind=Model&provider=horrd&limit=5' |
  jq -r '.items[] | select(.license == "CC0-1.0" and (.files | index("GLB")) and (.files | index("Source ZIP"))) | [.title, .page] | @tsv'
```

For the same search in an MCP client, call `search_assets` with `{"query":"chair","kind":"Model","provider":"horrd","limit":5}`. Ask the agent to keep only results with `CC0-1.0` in `license` and both `GLB` and `Source ZIP` in `files`.

[Build a catalog browser in JavaScript](examples/catalog-files.md). Resolve thumbnail URLs and show GLB or texture ZIP choices for a selected item without transferring files.

### Recover a missing asset link

If an asset link returns 404, search again by object name. A model title can change, and turning it into a URL can lead to a missing page. Copy the returned `page` field for the public link and use `id` for `get_asset`.

For example, to find a fiddle-leaf fig in an ivory pot, [search for “fiddle leaf fig”](https://horrd.com/v1/assets?provider=horrd&kind=Model&q=fiddle%20leaf%20fig&limit=3). In MCP, call `search_assets` with `{"query":"fiddle leaf fig","kind":"Model","provider":"horrd","limit":3}`. The matching model calls the pot an “ivory planter.” Check the preview and title against the original request before offering a match. If the finish or shape differs, explain the difference.

## Find CC0 GLB models by dimensions without MCP

Which coffee table fits a 1,200 × 650 mm space and a 12 MB download budget? The [smoked glass table](https://horrd.com/asset/universal-t10-folio-cc0) fits at 1,200 × 600 mm and 11,625,516 bytes. The trunk table misses by 18 mm in depth and exceeds the file budget.

Review the [portable skill](skills/horrd-model-fit/SKILL.md) and [Python script](skills/horrd-model-fit/scripts/fit.py). Install in a project with the [skills CLI](https://github.com/vercel-labs/skills) or run Python 3 directly from this repository.

```sh
npx skills add https://github.com/naurunnahansa/horrd-plugin --skill horrd-model-fit
```

```sh
python3 skills/horrd-model-fit/scripts/fit.py "coffee table" --width 1200 --depth 650 --bytes 12000000
```

Try a [coffee urn on a 360 mm counter](skills/horrd-model-fit/SKILL.md#fit-a-coffee-urn-on-a-360-mm-counter). The script fetches one public JSON file and fills missing Atlas measurements from the skill only for a matching catalog revision. Names and budgets stay local. Add `--manifest models.json` to reuse a saved [catalog](https://horrd.com/models/models.json) offline.

## Install in Claude Code

The [Claude Code plugin](claude/horrd/README.md) adds the `/horrd:find-assets` skill and connects to Horrd over HTTPS. Review the [marketplace](.claude-plugin/marketplace.json), [skill](claude/horrd/skills/find-assets/SKILL.md) and [MCP configuration](claude/horrd/.mcp.json) before installing.

```sh
claude plugin marketplace add naurunnahansa/horrd-plugin
claude plugin install horrd@horrd-tools
claude plugin list
```

Start a fresh Claude Code session. Try `/horrd:find-assets Compare a CC0 glass coffee table and a drum coffee table for a 650 mm depth limit. Use metadata only.`

The [glass table](https://horrd.com/asset/universal-t10-folio-cc0) fits at 600 mm. The [drum table](https://horrd.com/asset/universal-home-528-collection17-cc0) needs 1,000 mm but has fewer triangles. [Compare 16 sofa GLBs by footprint and file size](examples/sofa-fit.md), then try the tables in the [living room planner](https://horrd.com/models/living-room/).

## Install in Codex

Review the [plugin manifest](plugins/horrd/.codex-plugin/plugin.json), [server address](plugins/horrd/.mcp.json) and [skill](plugins/horrd/skills/find-assets/SKILL.md) before installing.

```sh
codex plugin marketplace add naurunnahansa/horrd-plugin
codex plugin add horrd@horrd-tools
codex plugin list
```

Start a new conversation. Try one of these prompts.

- Find a CC0 folding cafe chair and give me the GLB link.
- Compare Japanese maple and lavender previews for a patio.
- Find a wood texture and check which resolutions are available.

## Check the Horrd MCP connection without downloading assets

After installing in Claude Code or Codex, try this prompt in a new session.

> Call Horrd’s `catalog_stats` with no arguments. Show me the revision, total, models and textures. Stop there.

Compare the answer with [Horrd’s live catalog counts](https://horrd.com/v1/stats). When the revisions match, the counts should agree and models plus textures should equal the total. If the revisions differ, refresh both before comparing. This checks a real tool call without using a model or texture download.

**Seeing HTTP 405 on GET?** Opening the MCP URL in a browser or checking for an [optional event stream](https://modelcontextprotocol.io/specification/2025-11-25/basic/transports) can produce that response. In a successful Horrd SDK check, the POST requests for `initialize`, `notifications/initialized` and `tools/list` returned 200, 202 and 200, even with a GET 405 in between.

**Seeing repeated HTTP 400 on POST?** Check the [Streamable HTTP setup](https://horrd.com/developers/#connect-mcp) and use `https://horrd.com/mcp` as the server address. Reconnect and check for `catalog_stats` in the tool list. If it still fails, include the client version, failing method and status in a bug report. Leave out headers, credentials and private prompts.

## Read model dimensions by ID

[Look up a tire changer and a workbench in one request](examples/model-dimensions.md). The Python example reads named measurements, converts millimetres to metres and returns the Y-up dimensions for a Three.js scene.

[Plan a store display with repeated models](examples/model-dimensions.md#compare-many-cc0-models-with-one-catalog-request). Count shared GLB files once, budget triangles per copy and group previews in sheets of twelve.

[Hang a trailing pothos from a ceiling in Three.js](examples/hanging-plant.md). Align the loop with a hook and calculate how far the leaves hang above the floor.

## Choose a CC0 model pack for Blender or a game

For a whole collection, call `list_asset_packs` with `{}`. It compares ZIPs for [Garden plants](https://horrd.com/models/garden/), [Chairs](https://horrd.com/packs/cc0-chairs/) and [Cookware](https://horrd.com/packs/cc0-cookware/). Each pack contains 20 models. Use the [JSON manifest](https://horrd.com/packs/packs.json) for individual model IDs and pages.

> I have 200 MB for garden plants and cookware together. Use list_asset_packs to choose one GLB ZIP per pack. Show the total in bytes, remaining space, source pages and SHA-256 checksums. Leave the files on the server.

Garden Compact GLB and Cookware Realtime GLB total **190,664,918 bytes**, leaving 9,335,082 bytes under a decimal 200 MB limit. That budget covers compressed downloads. For a Blender asset browser library, look for the Blender library edition instead. Chairs currently offers GLB only.

[Compare ZIP and extracted sizes for all seven CC0 editions](examples/pack-storage.md). The compact garden and real-time cookware packs total 190.7 MB to download and 228.7 MB after extraction. Check your own ZIPs offline with Python.

[Check for duplicate textures across GLBs](examples/pack-storage.md#how-much-image-data-repeats-across-glb-files). In Horrd 300, repeated copies of embedded images account for 22.68% of the model bytes. Run the check offline on your own models.

Try a tighter constraint with the [CC0 pack index](https://horrd.com/packs/).

> I need all 20 chairs in a Blender asset library under 200 MB. Check the format and the byte limit separately. If either fails, tell me by how much or what is missing. Do not download anything.

The current Chairs ZIP contains GLBs and weighs 206,785,203 bytes. It exceeds the limit by 6,785,203 bytes. For a smaller scene, choose individual chairs from the [collection](https://horrd.com/packs/cc0-chairs/) and check their GLB sizes before importing them into Blender.

## How many fence panels fit in a 12 m gap?

[Set up a CC0 privacy fence in Blender](examples/fence-fit.md). Four panels fit. Use two Array modifiers to share posts and check the outside span before exporting.

## How many guardrails fit in eight metres?

[Reuse one GLB in React Three Fiber](examples/react-three-fiber/). [Try the browser demo](https://naurunnahansa.github.io/horrd-plugin/react-three-fiber/), space three guest chairs from their measured bounds and check the browser makes just one file request.

[Place traffic cones beside a guardrail in Blender](examples/roadside.md#place-three-traffic-cones-beside-a-guardrail-in-blender). Append two editable CC0 projects and repeat the cone with linked duplicates.

[Build a roadside scene in Three.js](examples/roadside.md). Place five sections with one GLB download and compare the dimensions of eight CC0 street props.

## Which GLB lamps include lights?

[Filter 60 lamp models by light type](https://naurunnahansa.github.io/horrd-plugin/lighting/). Preview each fixture, set quantities and check how many lights your room imports.

[Compare 60 free CC0 fixtures in Blender and Three.js](examples/lighting.md). A glass ring chandelier adds 19 point lights. An enamel pendant adds one. Check a local GLB offline or use the measurements to choose a set for your scene.

## Import a kitchen model at its original scale

[Fit an immersion blender and a food processor on a narrow counter](examples/counter-row.md). Get the required rotations, positions and file sizes for a row of CC0 models before downloading the GLBs.

[Compare Blender, Godot and Unity import routes](docs/import-hob.md) with the same 590 mm induction hob. Check the CC0 record and GLB size first, then verify scale in your editor. The guide links experimental integration branches and covers the DCC-MCP and BowerBot workflows.

## Set up a broadcast camera in Blender

[Place a working camera and area light beside two CC0 studio props](examples/studio-props.md). Includes tested coordinates, lens and diffuser checks, and import counts for 12 models.

## Build a vintage camera display under 20 MB

[Compare eight CC0 camera scans](docs/cameras.md) from Virtual Museums of Małopolska. Pick a centerpiece and use the offline calculator to fit more models into your remaining GLB budget.

## Find Smithsonian 3D scans and check the original source

> Find the smallest CC0 Smithsonian scan on Horrd. Check every result page and list all GLBs below 6,000,000 bytes with their original museum links. Use metadata only.

Call `search_assets` with `{"provider":"other","kind":"Model","query":"Smithsonian","limit":10}`. While `nextOffset` is not null, repeat the same search with that value as `offset` and the first response’s `revision`. Restart if the revision expires. Check that the number of distinct IDs equals `total`.

Pass each ID to `get_asset`. The provider `other` includes multiple sources. Check `source` for either `Smithsonian Institution` or `The Smithsonian Institution`, `license` for CC0-1.0 and `original` for the source record. Compare `files.GLB.bytes` before requesting any files.

In the [live search](https://horrd.com/v1/assets?q=Smithsonian&provider=other&kind=Model&limit=10) at revision `53fb3986`, five of sixteen scans fit. **The smallest was on page two.**

| Scan on Horrd | GLB bytes | Original record |
|---|---:|---|
| [Madam C. J. Walker hair product tin](https://horrd.com/asset/other-smithsonian-walker-hair-tin) | 4,976,132 | [Smithsonian](https://sketchfab.com/3d-models/tin-for-madame-cj-walkers-wonderful-hair-grow-13e41c12fbd14ce79f5778bbf1e32d95) |
| [Muslim Farms cardboard egg carton](https://horrd.com/asset/other-smithsonian-muslim-farms-carton) | 5,557,212 | [Smithsonian](https://sketchfab.com/3d-models/egg-carton-from-muslim-farms-34718f6a4bac43cbae72ad80d135c68e) |
| [Henry trough battery](https://horrd.com/asset/other-smithsonian-henry-battery) | 5,565,352 | [Smithsonian](https://sketchfab.com/3d-models/henry-trough-battery-edbde4c87c1a4482a2df4ec95ecf37a0) |
| [Morse–Vail telegraph key](https://horrd.com/asset/other-smithsonian-morse-vail-key) | 5,615,756 | [Smithsonian](https://sketchfab.com/3d-models/morse-vail-telegraph-key-a5b108e3132d46b696c36310c2314ed8) |
| [Blue and white Jingdezhen baluster vase](https://horrd.com/asset/other-smithsonian-baluster-vase) | 5,927,732 | [Smithsonian](https://sketchfab.com/3d-models/baluster-vase-from-a-five-piece-garniture-76a3f7bf75d049458dfaa48aa342e0b8) |

Reproduce the comparison with the [Python example](examples/museum_scans.py) from the repository root. It reads public REST metadata using the standard library. The revision pins the search pages. Detail requests read current records, so sizes can change.

```sh
python3 examples/museum_scans.py --under 6000000
```

Raise the limit to `--under 8000000` and twelve scans qualify, including the [floral cotton feedsack dress](https://horrd.com/asset/other-si-2612be461f42) and the [fluted giant clam shell](https://horrd.com/asset/other-si-4f08856d40e1). Both have IDs beginning with `other-si-`. Filtering by `other-smithsonian-` alone would skip them. Use the source credit to identify the institution.

The [baluster vase record](https://sketchfab.com/3d-models/baluster-vase-from-a-five-piece-garniture-76a3f7bf75d049458dfaa48aa342e0b8) identifies the vase as part of a five-piece garniture. The GLB contains the vase body only.

## Find the models from Nagi Mart

[Plan a shoot and calculate shared GLB downloads](https://naurunnahansa.github.io/horrd-plugin/shot-planner/) across eight camera views.

[Browse 17 CC0 props by camera view](docs/nagi.md). Compare the eight shots, find the files shared between views and calculate a download budget with the offline Python example.

## Search by the parts in a scene

Will a boom mic stand fit on a one-metre stage deck with 50 mm to spare on every side? The [stage and entrance guide](docs/scene-search.md) walks through two examples with measured CC0 models, prompts for Claude Code and Codex, and ten catalog search terms.

## Choose CC0 3D models for a street scene

Which bicycle fits a 14 MB download budget when three copies are visible? The [bike station example](examples/bike-station.md) compares three GLB models, checks triangle counts and gives you a prompt to try with an MCP agent. You can reproduce the result with [a short Python script](examples/bike_station.py) using only public metadata.

## Find small GLB models by dimensions

The [desk drawer example](examples/fit-props.md) checks which [CC0 props under 2 MB](https://horrd.com/models/small-glb/) fit a given space. Try a quarter turn, set a triangle limit and get a JSON shortlist with [Python](examples/fit_props.py). No model downloads are needed.

[Lay out a storefront in Blender or Three.js](https://naurunnahansa.github.io/horrd-plugin/storefront/). Choose an entrance, fit equal rows of display windows and export the model positions as JSON.

## Troubleshoot missing GLB textures in raylib

[Compare raylib builds with and without JPEG support](examples/raylib.md). Test two small models in C or Odin and inspect the results for all 39 GLBs.

## Check GLB geometry in PlayCanvas

[Count triangles across mesh instances](examples/playcanvas.md) with a local HTML example. Compare all 39 GLBs below 2 MB and see why four basket dollies use 198,624 scene triangles.

## Measure draw calls in Three.js

[Compare five chair GLBs in a seating layout](https://naurunnahansa.github.io/horrd-plugin/chair-rows/). Test row widths, gaps and visible copies. For 24 seats, swapping the folding café chair for the oak library chair saves 634,272 triangles.

[Filter 36 free CC0 models at or below 10,000 triangles](https://naurunnahansa.github.io/horrd-plugin/triangle-budget/). Set a maximum GLB size and the number of visible copies, then save matching model links and costs as a CSV.

The [39-model GLB benchmark](examples/glb-render-cost.md) compares download size, mesh triangles and work submitted to WebGL. Use the [frame counter](examples/measure-model.mjs) with your own static GLB or filter the [CSV results](examples/glb-render-cost.csv).

## Choose PBR textures for Blender

Two 2K sets exceed a 28 MB source budget by 290,312 bytes. The [wood and brick example](examples/texture-budget.md) shows how to give the closer surface more detail. Try the MCP prompt or run the [Python selector](examples/texture_budget.py) against live metadata.

## Plan an airport check-in scene

[How many baggage trolleys fit beside a check-in desk?](examples/airport-terminal.md) Give an agent a row width, a triangle limit and a download budget. The Python example reads three CC0 model records, counts repeated trolleys and returns the centre of each bounding box without downloading any GLBs.

## Choose props for a dental clinic scene

[Try the dental clinic calculator](https://naurunnahansa.github.io/horrd-plugin/) to compare five models, change quantities and export a CSV with the CC0 source pages. Reusing a GLB adds triangles for each visible copy while counting the download once.

The [dental clinic example](examples/clinic-props.md) compares five CC0 models using the [Horrd model dataset](https://horrd.com/models/data/). See how swapping a rolling stool for a patient monitor changes the total download size and triangle count. Run the [Python budget check](examples/clinic_props.py) against a local CSV or the live catalog.

## Fit garage props along a wall

[Add collision to a Godot 4 workbench](examples/godot-workbench.md). Run [ten collision checks in GDScript](examples/check_workbench.gd) or use the offline Python check. Tested in Godot 4.8 with the [CC0 workbench GLB](https://horrd.com/asset/universal-home-961-collection39-cc0).

[Fit a workbench, tool chest and three pegboards on a 3 m wall](examples/pegboard.md). The Python example uses the [CC0 garage models](https://horrd.com/models/utility/) to calculate placement, unique GLB bytes and triangle counts for repeated objects.

The [workshop layout example](examples/workshop.md) checks eight orientations of three [CC0 auto repair models](https://horrd.com/models/service-stations/). Change the wall length, depth or gap to see which arrangements fit before importing the GLBs.

## ChatGPT and portable packages

If your account and workspace allow custom MCP servers, you can connect to Horrd directly. This independent project has no confirmed ChatGPT directory listing.

1. Open Plugins in ChatGPT. Select **+** and **Add custom MCP server**.
2. Name it **Horrd** and describe it as a search tool for 3D models and textures. Use `https://horrd.com/mcp` as the public endpoint and choose no authentication.
3. Read the connection warning and [what Horrd receives](#data-and-limits). If you choose to continue, create the plugin and review the discovered tools.
4. In a new chat, ask Horrd to run `catalog_stats` and report the number of models and textures. Compare the revision and counts with the [live catalog statistics](https://horrd.com/v1/stats). This check fetches no model files.

See [OpenAI’s connection guide](https://developers.openai.com/plugins/deploy/connect-chatgpt) for workspace requirements and troubleshooting. The [release archives](https://github.com/naurunnahansa/horrd-plugin/releases) include the OpenAI compatibility bundle and a separate Agent Plugins 1.0 bundle.

## What can the Horrd MCP server do?

The [public server](https://horrd.com/developers/) advertises eight read-only tools. To check a directory’s labels against the server, list its tools with curl and jq. This sends no search terms or model IDs and fetches no files.

```sh
curl -fsS https://horrd.com/mcp \
  -H 'Content-Type: application/json' \
  -H 'Accept: application/json, text/event-stream' \
  --data '{"jsonrpc":"2.0","id":1,"method":"tools/list","params":{}}' |
  jq -r '.result.tools[] | [.name, (.annotations.readOnlyHint | tostring)] | @tsv'
```

The second column shows the server’s own read-only hint. Your client still controls which calls it allows.

| Task | Tools |
| --- | --- |
| Find models, textures and packs | `search_assets`, `list_asset_packs`, `catalog_stats` |
| Check licenses and compare previews | `get_asset`, `preview_asset`, `contact_sheet` |
| Check the remaining quota and request a file link | `download_quota`, `get_download` |

For example, `contact_sheet` returns a comparison of up to 12 previews. It leaves the catalog unchanged. Opening a link returned by `get_download` is a separate file request.

## Data and limits

Search terms, selected asset IDs and tool parameters go to Horrd. Keep confidential project information out of queries. Searching, inspecting previews and getting links do not download model archives. File transfers and 3D views share a daily allowance of 100 transfers per public IP. [Check the remaining allowance](https://horrd.com/v1/quota) before a batch. It resets at midnight UTC. Check the license and provider on each asset page. The MIT license here covers the plugin code only. The Horrd logo identifies the project.

[Website and plugin privacy](https://horrd.com/privacy/) · [Support](https://horrd.com/about/#contact)

Questions or issues? Contact hello@horrd.com or open a repository issue.
