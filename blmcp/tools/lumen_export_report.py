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
from blmcp.tools.lumen_export_report_toolcode import Params
from mcp.server.fastmcp import FastMCP  # pylint: disable=import-error,no-name-in-module
from mcp.types import ToolAnnotations  # pylint: disable=import-error,no-name-in-module

_TOOL_CALL = toolcode_wrap_with_calling_convention(toolcode_load_from_filepath(__file__))


def register(mcp: FastMCP) -> None:
    @mcp.tool(
        annotations=ToolAnnotations(
            title="Export Lumen Report",
            destructiveHint=True,
        )
    )
    def lumen_export_report(
        object_name: str | None = None,
        filepath: str = "lumen_report",
        file_format: str = "PNG",
    ) -> dict[str, object]:
        """
        Generate an A4 illuminance report (PNG or PDF) for a Lumen_Graph.

        Uses the active graph object by default.
        """
        p = Params(object_name=object_name, filepath=filepath, file_format=file_format)
        code = toolcode_format_call(_TOOL_CALL, p)
        return send_code(code, strict_json=True)