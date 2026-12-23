# Horrd for ChatGPT and Codex

Search free 3D models and textures, compare previews and check file details from the [Horrd catalog](https://horrd.com/). The plugin connects to a public, read-only [MCP server](https://horrd.com/developers/) over HTTPS. No API key or local server is needed.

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

## Choose CC0 3D models for a street scene

Which bicycle fits a 14 MB download budget when three copies are visible? The [bike station example](examples/bike-station.md) compares three GLB models, checks triangle counts and gives you a prompt to try with an MCP agent. You can reproduce the result with [a short Python script](examples/bike_station.py) using only public metadata.

## Find small GLB models by dimensions

The [desk drawer example](examples/fit-props.md) checks which [CC0 props under 2 MB](https://horrd.com/models/small-glb/) fit a given space. Try a quarter turn, set a triangle limit and get a JSON shortlist with [Python](examples/fit_props.py). No model downloads are needed.

## ChatGPT and portable packages

The [release archives](https://github.com/naurunnahansa/horrd-plugin/releases) contain the OpenAI compatibility bundle and a separate Agent Plugins 1.0 bundle. This is an independent project. There is no confirmed public ChatGPT directory listing. In ChatGPT environments supporting custom MCP servers, the [OpenAI setup guide](https://developers.openai.com/plugins/build/plugins) describes how to register a server. The URL is `https://horrd.com/mcp` with no authentication.

## Data and limits

Search terms, selected asset IDs and tool parameters go to Horrd. Keep confidential project information out of queries. Searching, inspecting previews and getting links do not download model archives. File requests are subject to a shared public IP quota. Check the license and provider on each asset page. The MIT license here covers the plugin code only. The Horrd logo identifies the project.

[Website and plugin privacy](https://horrd.com/privacy/) · [Support](https://horrd.com/about/#contact)

Questions or issues? Contact hello@horrd.com or open a repository issue.
