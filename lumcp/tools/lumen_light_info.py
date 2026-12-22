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
from lumcp.tools.lumen_light_info_toolcode import Params
from mcp.server.fastmcp import FastMCP  # pylint: disable=import-error,no-name-in-module
from mcp.types import ToolAnnotations  # pylint: disable=import-error,no-name-in-module

_TOOL_CALL = toolcode_wrap_with_calling_convention(toolcode_load_from_filepath(__file__))


def register(mcp: FastMCP) -> None:
    @mcp.tool(
        annotations=ToolAnnotations(
            title="Inspect Lumen Light",
            readOnlyHint=True,
        )
    )
    def lumen_light_info(
        name: str | None = None,
    ) -> dict[str, object]:
        """
        Inspect a photometric (Lumen Pro) light object.

        Returns the object transforms, light type, the IES profile metadata
        (ies_name, file version, lumens, lamps, candela, angles, temperature)
        and a summary of the node-tree wiring (IES / Blackbody / Group nodes).

        name defaults to the active object. Pass an explicit object name to
        inspect any light. Returns an error if the object is not a Lumen light.
        """
        p = Params(name=name)
        code = toolcode_format_call(_TOOL_CALL, p)
        return send_code(code, strict_json=True)
