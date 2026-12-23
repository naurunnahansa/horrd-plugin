# Horrd for Claude Code

Search [free 3D models and textures](https://horrd.com/) from a Claude Code project. Compare dimensions, GLB sizes and mesh counts before choosing files. Horrd publishes its own models under CC0. Check partner records for the original provider and license.

## Install

Inspect the [server configuration](.mcp.json) and [find-assets skill](skills/find-assets/SKILL.md) first. This community plugin uses Horrd's public HTTPS endpoint without a Horrd account or API key. Your existing Claude Code usage limits still apply.

```sh
claude plugin marketplace add naurunnahansa/horrd-plugin
claude plugin install horrd@horrd-tools
claude plugin list
```

Start a fresh Claude Code session. Check the connection with `/mcp`. If you already connected Horrd manually, use one connection to avoid duplicate tools.

## Try a catalog lookup

```text
/horrd:find-assets Find a CC0 coffee table with a depth of 650 mm or less. Compare its GLB size and triangle count with a drum table. Cite both model pages. Use metadata only.
```

Compare the result with the [living room planner](https://horrd.com/models/living-room/). For a scene with a tight transfer budget, try the [GLB collection under 2 MB](https://horrd.com/models/small-glb/). An empty search can mean that the catalog has no matching entry. Ask for the closest alternatives and check the dimensions before relaxing your constraints.

## Data and permissions

The plugin supplies one skill and a remote MCP server. It has no local executable or hooks. The server receives your tool arguments, such as search terms and asset IDs. Use generic descriptions and keep private project details out of prompts. File transfers use a shared daily allowance. [Privacy](https://horrd.com/privacy/) · [API and MCP documentation](https://horrd.com/developers/) · [Support](https://horrd.com/about/#contact).

To remove the plugin, run `claude plugin uninstall horrd@horrd-tools`. See the [Claude Code plugin documentation](https://code.claude.com/docs/en/discover-plugins) for marketplace management.
