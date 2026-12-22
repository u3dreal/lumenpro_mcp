# SPDX-FileCopyrightText: 2026 Gregor Quade (u3dreal)
#
# SPDX-License-Identifier: GPL-3.0-or-later

# pylint: disable=C0114  # See tool doc-string.

__all__ = (
    "register",
)

from lumcp.tools_helpers import (
    toolcode_format_call,
    toolcode_load_from_filepath,
    toolcode_wrap_with_calling_convention,
)
from lumcp.tools_helpers.connection import send_code
from lumcp.tools.lumen_update_matplotlib_toolcode import Params
from mcp.server.fastmcp import FastMCP  # pylint: disable=import-error,no-name-in-module
from mcp.types import ToolAnnotations  # pylint: disable=import-error,no-name-in-module

_TOOL_CALL = toolcode_wrap_with_calling_convention(toolcode_load_from_filepath(__file__))


def register(mcp: FastMCP) -> None:
    @mcp.tool(
        annotations=ToolAnnotations(
            title="Update Matplotlib ISO Lines",
            destructiveHint=True,
        )
    )
    def lumen_update_matplotlib(
        object_name: str | None = None,
        iso_color: str | None = None,
    ) -> dict[str, object]:
        """
        Re-render the matplotlib ISO-line overlay on a Lumen_Graph.

        The graph must be in MATHPLOTLIB mode (set via lumen_graph_settings).
        Optionally change iso_color before rendering. Uses the active object
        by default. Does not re-bake - only re-draws the ISO lines.
        """
        p = Params(object_name=object_name, iso_color=iso_color)
        code = toolcode_format_call(_TOOL_CALL, p)
        return send_code(code, strict_json=True)