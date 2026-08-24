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
from blmcp.tools.lumen_clear_graph_toolcode import Params
from mcp.server.fastmcp import FastMCP  # pylint: disable=import-error,no-name-in-module
from mcp.types import ToolAnnotations  # pylint: disable=import-error,no-name-in-module

_TOOL_CALL = toolcode_wrap_with_calling_convention(toolcode_load_from_filepath(__file__))


def register(mcp: FastMCP) -> None:
    @mcp.tool(
        annotations=ToolAnnotations(
            title="Clear Lumen Graph",
            destructiveHint=True,
        )
    )
    def lumen_clear_graph(
        object_name: str | None = None,
    ) -> dict[str, object]:
        """
        Clear a Lumen_Graph back to a plain mesh.

        Uses the active object by default. Removes the lumen_type tag, the
        stored lux statistics, the Lumen_data_vis material and any geometry
        nodes modifiers (bars / values), leaving the raw mesh untouched.
        """
        p = Params(object_name=object_name)
        code = toolcode_format_call(_TOOL_CALL, p)
        return send_code(code, strict_json=True)
