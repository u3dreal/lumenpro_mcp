# LumenPro MCP

An MCP (Model Context Protocol) server for **Blender + Lumen Pro**.

This is a standalone fork/extension of the Blender MCP server
(blender.org/lab/mcp-server). It exposes **all** the stock Blender MCP tools
(execute code, object summaries, screenshots, render, docs search) **plus**
Lumen Pro knowledge:

- `search_lumen_docs` — full-text search over the bundled Lumen Pro manual.
- `lumen://manual` / `lumen://manual/chapter-N` / `lumen://glossary` —
  read the manual as MCP resources.
- The server still needs the stock **Blender MCP add-on** running inside
  Blender to talk to the scene (the TCP socket bridge on `localhost:9876`).

```
AI client ⇐ MCP/stdio ⇒  lumenpro-mcp  ⇐ TCP socket ⇒  Blender + MCP addon
```

## Prerequisites

1. Blender 5.1+ with the **Blender Lab MCP add-on** installed and enabled
   (https://lab.blender.org/ → find "MCP", install, enable, server auto-starts).
2. `uv` (one-time) — https://docs.astral.sh/uv/

## Install / run

The package is designed to be run straight from this folder with `uv`:

```
uv --directory /path/to/lumenpro_mcp run lumenpro-mcp
```

First run creates a virtualenv and installs the dependencies
(`mcp[cli]`, `docutils`, `pyyaml`).

## opencode config

```json
"mcp": {
  "lumenpro": {
    "type": "local",
    "command": ["uv", "--directory", "/path/to/lumenpro_mcp", "run", "lumenpro-mcp"],
    "enabled": true
  }
}
```

## Layout

```
lumenpro_mcp/
├── pyproject.toml            # entry point: lumenpro-mcp
├── blmcp/                    # stock Blender MCP server code (GPL-3.0, Blender Foundation)
│   ├── tools/                # tools; one module per tool, auto-discovered
│   │   ├── search_lumen_docs.py   # NEW: Lumen manual search
│   │   ├── lumen_docs.py          # NEW: lumen://manual + lumen://glossary resources
│   │   └── ...                    # stock tools (unchanged)
│   ├── tools_helpers/        # shared helpers (search, connection, RST parse)
│   └── data/
│       ├── api/              # Blender Python API reference (RST)
│       ├── manual/           # Blender user manual (RST)
│       └── lumen/            # NEW: Lumen Pro manual (RST) + glossary
```

## Regenerating the Lumen manual RST

The `data/lumen/` RST files are generated from the wiki
(`Lumen2/docs/manual/00-wiki.html`) by
`Lumen2/scripts/export_lumenpro_mcp_docs.py`. The wiki stays the single
source of truth; the RST is a build artifact.

## Credits

The server and bridge code is derived from
[Blender MCP](https://www.blender.org/lab/mcp-server/) —
GPL-3.0-or-later, © Blender Foundation. Lumen Pro additions © 2026 Gregor
Quade (u3dreal), lumenpro.eu.
