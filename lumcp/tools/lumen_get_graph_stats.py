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
from lumcp.tools.lumen_get_graph_stats_toolcode import Params
from mcp.server.fastmcp import FastMCP  # pylint: disable=import-error,no-name-in-module
from mcp.types import ToolAnnotations  # pylint: disable=import-error,no-name-in-module

_TOOL_CALL = toolcode_wrap_with_calling_convention(toolcode_load_from_filepath(__file__))


def register(mcp: FastMCP) -> None:
    @mcp.tool(
        annotations=ToolAnnotations(
            title="Get Lumen Graph Stats",
            readOnlyHint=True,
        )
    )
    def lumen_get_graph_stats(
        object_name: str | None = None,
    ) -> dict[str, object]:
        """
        Return min/mean/max lux, uniformity (min/mean, min/max) and
        percent of pixels above 100/300/500/750 lux for a Lumen_Graph.

        Uses the active object by default.
        """
        p = Params(object_name=object_name)
        code = toolcode_format_call(_TOOL_CALL, p)
        return send_code(code, strict_json=True)