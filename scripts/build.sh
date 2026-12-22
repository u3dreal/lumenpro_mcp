#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
DIST_DIR="$ROOT_DIR/dist"
DEFAULT_BLENDER="/Users/drquader/Desktop/Blender.app/Contents/MacOS/Blender"
BLENDER_BIN="${BLENDER_BIN:-$DEFAULT_BLENDER}"

if [[ ! -x "$BLENDER_BIN" ]]; then
    if command -v blender >/dev/null 2>&1; then
        BLENDER_BIN="$(command -v blender)"
    else
        echo "Error: Blender binary not found: $BLENDER_BIN" >&2
        echo "Set BLENDER_BIN to the Blender executable." >&2
        exit 1
    fi
fi

if [[ ! -x "$ROOT_DIR/.venv/bin/python" ]]; then
    PYTHON_BIN="${PYTHON_BIN:-python3}"
else
    PYTHON_BIN="$ROOT_DIR/.venv/bin/python"
fi

mkdir -p "$DIST_DIR"

echo "==> Building Blender add-on"
"$BLENDER_BIN" --background --command extension build \
    --source-dir "$ROOT_DIR/addon/blender_mcp_addon" \
    --output-dir "$DIST_DIR"

echo "==> Building MCP server zip for uvx"
VERSION="$("$PYTHON_BIN" -c 'import json, sys; print(json.load(open(sys.argv[1], encoding="utf-8"))["version"])' "$ROOT_DIR/manifest.json")"
MCP_ZIP="$DIST_DIR/lumenpro_mcp-${VERSION}.zip"
rm -f "$MCP_ZIP"
(
    cd "$ROOT_DIR"
    zip -qr "$MCP_ZIP" \
        pyproject.toml README.md LICENSE requirements.txt lumcp \
        -x '*/__pycache__/*' '*.pyc' '*.DS_Store'
)

echo "==> Building MCPB bundle"
MCPB_PATH="$DIST_DIR/lumenpro-mcp-${VERSION}.mcpb"
MCPB_FILES=(
    manifest.json
    blender_icon.png
    pyproject.toml
    requirements.txt
    README.md
    LICENSE
    lumcp
    addon
)
if [[ -f "$ROOT_DIR/uv.lock" ]]; then
    MCPB_FILES+=(uv.lock)
fi
rm -f "$MCPB_PATH"
(
    cd "$ROOT_DIR"
    zip -qr "$MCPB_PATH" "${MCPB_FILES[@]}" \
        -x '*/__pycache__/*' '*.pyc' '*.DS_Store'
)

echo "==> Build complete"
ls -lh "$DIST_DIR"
