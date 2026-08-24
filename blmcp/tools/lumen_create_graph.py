# SPDX-FileCopyrightText: 2026 Gregor Quade (u3dreal)
#
# SPDX-License-Identifier: GPL-3.0-or-later

# pylint: disable=C0114  # See tool doc-string.

__all__ = (
    "register",
)

from blmcp.tools_helpers import (
    toolcode_format_call,
    toolcode_load_from_filepath,
    toolcode_wrap_with_calling_convention,
)
from blmcp.tools_helpers.connection import send_code
from blmcp.tools.lumen_create_graph_toolcode import Params
from mcp.server.fastmcp import FastMCP  # pylint: disable=import-error,no-name-in-module
from mcp.types import ToolAnnotations  # pylint: disable=import-error,no-name-in-module

_TOOL_CALL = toolcode_wrap_with_calling_convention(toolcode_load_from_filepath(__file__))


def register(mcp: FastMCP) -> None:
    @mcp.tool(
        annotations=ToolAnnotations(
            title="Create Lumen Graph",
            destructiveHint=True,
        )
    )
    def lumen_create_graph(
        object_name: str | None = None,
        cell_size: float | None = None,
        graph_mode: str | None = None,
    ) -> dict[str, object]:
        """
        Convert an existing flat mesh into a Lumen_Graph (analysis plane) and bake it.

        Uses the active object by default. *graph_mode* is one of
        TEXTURE | MATHPLOTLIB | BARS | VALUES. Returns the graph and its lux stats.
        """
        p = Params(
            object_name=object_name,
            cell_size=cell_size,
            graph_mode=graph_mode,
        )
        code = toolcode_format_call(_TOOL_CALL, p)
        return send_code(code, strict_json=True)