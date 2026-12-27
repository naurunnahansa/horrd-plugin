# Horrd for Claude Code, ChatGPT and Codex

Search free 3D models and textures, compare previews and check file details from the [Horrd catalog](https://horrd.com/). The plugin connects to a public, read-only [MCP server](https://horrd.com/developers/) over HTTPS. No API key or local server is needed.

## Install in Claude Code

The [Claude Code plugin](claude/horrd/README.md) adds the `/horrd:find-assets` skill and connects to Horrd over HTTPS. Review the [marketplace](.claude-plugin/marketplace.json), [skill](claude/horrd/skills/find-assets/SKILL.md) and [MCP configuration](claude/horrd/.mcp.json) before installing.

```sh
claude plugin marketplace add naurunnahansa/horrd-plugin
claude plugin install horrd@horrd-tools
claude plugin list
```

Start a fresh Claude Code session. Try `/horrd:find-assets Compare a CC0 glass coffee table and a drum coffee table for a 650 mm depth limit. Use metadata only.`

The [glass table](https://horrd.com/asset/universal-t10-folio-cc0) fits at 600 mm. The [drum table](https://horrd.com/asset/universal-home-528-collection17-cc0) needs 1,000 mm but has fewer triangles. Compare either with a sofa in the [living room planner](https://horrd.com/models/living-room/).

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

## Search by the parts in a scene

Will a boom mic stand fit on a one-metre stage deck with 50 mm to spare on every side? The [stage and entrance guide](docs/scene-search.md) walks through two examples with measured CC0 models, prompts for Claude Code and Codex, and ten catalog search terms.

## Choose CC0 3D models for a street scene

Which bicycle fits a 14 MB download budget when three copies are visible? The [bike station example](examples/bike-station.md) compares three GLB models, checks triangle counts and gives you a prompt to try with an MCP agent. You can reproduce the result with [a short Python script](examples/bike_station.py) using only public metadata.

## Find small GLB models by dimensions

The [desk drawer example](examples/fit-props.md) checks which [CC0 props under 2 MB](https://horrd.com/models/small-glb/) fit a given space. Try a quarter turn, set a triangle limit and get a JSON shortlist with [Python](examples/fit_props.py). No model downloads are needed.

## Choose PBR textures for Blender

Two 2K sets exceed a 28 MB source budget by 290,312 bytes. The [wood and brick example](examples/texture-budget.md) shows how to give the closer surface more detail. Try the MCP prompt or run the [Python selector](examples/texture_budget.py) against live metadata.

## Choose props for a dental clinic scene

The [dental clinic example](examples/clinic-props.md) compares five CC0 models using the [Horrd model dataset](https://horrd.com/models/data/). See how swapping a rolling stool for a patient monitor changes the total download size and triangle count. Run the [Python budget check](examples/clinic_props.py) against a local CSV or the live catalog.

## Fit garage props along a wall

The [workshop layout example](examples/workshop.md) checks eight orientations of three [CC0 auto repair models](https://horrd.com/models/service-stations/). Change the wall length, depth or gap to see which arrangements fit before importing the GLBs.

## ChatGPT and portable packages

The [release archives](https://github.com/naurunnahansa/horrd-plugin/releases) contain the OpenAI compatibility bundle and a separate Agent Plugins 1.0 bundle. This is an independent project. There is no confirmed public ChatGPT directory listing. In ChatGPT environments supporting custom MCP servers, the [OpenAI setup guide](https://developers.openai.com/plugins/build/plugins) describes how to register a server. The URL is `https://horrd.com/mcp` with no authentication.

## Data and limits

Search terms, selected asset IDs and tool parameters go to Horrd. Keep confidential project information out of queries. Searching, inspecting previews and getting links do not download model archives. File requests are subject to a shared public IP quota. Check the license and provider on each asset page. The MIT license here covers the plugin code only. The Horrd logo identifies the project.

[Website and plugin privacy](https://horrd.com/privacy/) · [Support](https://horrd.com/about/#contact)

Questions or issues? Contact hello@horrd.com or open a repository issue.
