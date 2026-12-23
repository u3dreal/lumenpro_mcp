# Lumen Pro MCP

An MCP (Model Context Protocol) server, Blender add-on, and optional chat client for
**Blender + Lumen Pro**, all maintained in one repository.

This project is derived from and extends the Blender MCP server by Blender
Authors (https://projects.blender.org/lab/blender_mcp,
https://www.blender.org/lab/mcp-server/), licensed under GPL-3.0-or-later.
It exposes all stock Blender MCP tools
(execute code, object summaries, screenshots, render, Blender docs search) plus Lumen
Pro knowledge and tools:

- `search_lumen_docs` searches the bundled Lumen Pro manual.
- `lumen://manual`, `lumen://manual/chapter-N`, and `lumen://glossary` expose the
  Lumen Pro manual as MCP resources.
- The Lumen Pro tools drive Lumen graphs, photometric lights, IES files, CIE sky,
  glazing, reports, and related features inside Blender.
- The repository includes the matching Blender add-on, so no separate Blender Lab
  extension repository is required.

```
MCP client  <-- MCP/stdio -->  lumenpro-mcp  <-- TCP/localhost:9876 -->  Blender add-on
```

## Requirements

- Blender 5.1 or newer.
- Lumen Pro installed and enabled in Blender for the Lumen tools.
- Lumen Pro 2.2.10 or newer for the Instance Light on Mesh tool.
- Python 3.10 or newer for the MCP server.
- `uv` (recommended) or a Python virtual environment.

## Install the Blender add-on

Download `lumcp-addon-0.1.0.zip` from the
[GitHub release](https://github.com/u3dreal/lumenpro_mcp/releases/tag/v0.1.0).

Install it from a terminal:

```sh
blender --command extension install-file /path/to/lumcp-addon-0.1.0.zip --repo=user_default
```

Or install the zip in Blender: **Preferences > Add-ons > Install from Disk**, select
`lumcp-addon-0.1.0.zip`, then enable **Lumen Pro MCP**.

After installation, enable **Lumen Pro MCP** in Blender's Preferences > Add-ons.
The add-on preferences contain the MCP Bridge Server controls, host, port, and
auto-start option. The default bridge listens on `localhost:9876`.

For development builds, run `make build_addon`; the extension zip is written to `dist/`.

## Run the MCP server

Download `lumenpro_mcp-0.1.0.zip` or `lumenpro-mcp-0.1.0.mcpb` from the
[GitHub release](https://github.com/u3dreal/lumenpro_mcp/releases/tag/v0.1.0).

Run the release zip with `uvx`:

```sh
uvx --from /path/to/lumenpro_mcp-0.1.0.zip lumenpro-mcp
```

Or open `lumenpro-mcp-0.1.0.mcpb` with an MCPB-compatible client.

For development, run directly from the repository with `uv`:

```sh
uv --directory /path/to/lumenpro_mcp run lumenpro-mcp
```

You can also install it into a virtual environment:

```sh
python -m venv .venv
source .venv/bin/activate
pip install -e .
lumenpro-mcp
```

Use `lumenpro-mcp --help` for HTTP transport and other CLI options. The server and
its bundled documentation data are also described by the MCPB metadata in
`manifest.json`.

## Client configuration

Example MCP client configuration for the release server zip:

```json
"mcp": {
  "lumenpro": {
    "type": "local",
    "command": ["uvx", "--from", "/path/to/lumenpro_mcp-0.1.0.zip", "lumenpro-mcp"],
    "enabled": true
  }
}
```

Replace `/path/to/lumenpro_mcp-0.1.0.zip` with the absolute path to the downloaded
release zip. If you run from a repository checkout, use:

```json
"command": ["uv", "--directory", "/path/to/lumenpro_mcp", "run", "lumenpro-mcp"]
```

For local LLM setup with `llama.cpp`, see `readme_local_llm.rst`. The complete list
of MCP tools is in `readme_tools.rst`.

## Repository layout

```
lumenpro_mcp/
├── lumcp/                    # MCP server package (entry point: lumenpro-mcp)
│   ├── tools/                # MCP tools, auto-discovered at startup
│   ├── tools_helpers/        # Shared search, RST, and connection helpers
│   └── data/
│       ├── prompts.yml       # Server instructions
│       ├── api/              # Blender Python API reference (RST)
│       ├── manual/           # Blender user manual (RST)
│       └── lumen/            # Lumen Pro manual chapters and glossary (RST)
├── addon/
│   └── blender_mcp_addon/    # Blender 5.1 extension source
├── chat_client/              # Optional local chat client
├── tests/                    # Unit and Blender integration tests
├── _misc/                    # Maintenance and documentation scripts
├── Makefile                  # Test, build, check, and documentation targets
├── manifest.json             # MCPB bundle metadata
├── readme_tools.rst          # Generated tool listing
├── readme_local_llm.rst      # Local LLM guide
├── pyproject.toml            # Python package metadata
└── LICENSE                   # GPL-3.0-or-later
```

## Development

The repository contains dev checks and tests:

```sh
make test_unit          # Unit tests, no Blender required
make build_addon        # Build the Blender extension into dist/
make check_all          # Ruff, mypy, vulture, license, ASCII, namespace checks
make readme_update      # Regenerate readme_tools.rst from tool docstrings
```

The Blender integration test requires `BLENDER_BIN` or `blender` in `PATH`. Tool
listings and status snapshots are checked by `tests/test_tool_listing.py` and the
Blender integration tests.

## Regenerating the Lumen manual RST

The `lumcp/data/lumen/` RST files are generated from the wiki
(`Lumen2/docs/manual/00-wiki.html`) by
`Lumen2/scripts/export_lumenpro_mcp_docs.py`. The wiki remains the source of truth;
the RST files are build artifacts.

## Support

If you run into problems or need help, visit the Lumen Pro Discord community:

https://discord.gg/7MnESUq8XV

## Credits and license

This repository is a modified derivative of
[Blender MCP](https://projects.blender.org/lab/blender_mcp)
(https://www.blender.org/lab/mcp-server/) by Blender Authors, licensed under
GPL-3.0-or-later. The server, add-on, tests, and tooling were ported from that
project. Lumen Pro modifications include the `lumcp` package rename, bundled
Lumen Pro documentation and tools, build scripts, packaging changes, and Lumen
Pro branding. Lumen Pro additions are copyright 2026 Gregor Quade (u3dreal),
https://lumenpro.eu/.

Upstream source is available at
https://projects.blender.org/lab/blender_mcp and Blender MCP is licensed under
GPL-3.0-or-later. Applicable copyright and license notices are retained in the
source files and bundled `LICENSE` files.

This repository is licensed under GPL-3.0-or-later. See `LICENSE`.
