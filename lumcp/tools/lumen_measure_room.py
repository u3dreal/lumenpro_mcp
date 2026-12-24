# SPDX-FileCopyrightText: 2026 Gregor Quade (u3dreal)
#
# SPDX-License-Identifier: GPL-3.0-or-later

# pylint: disable=C0114  # See tool doc-string.

__all__ = (
    "register",
)

from mcp.server.fastmcp import FastMCP  # pylint: disable=import-error,no-name-in-module
from mcp.types import ToolAnnotations  # pylint: disable=import-error,no-name-in-module

from lumcp.tools.lumen_measure_room_toolcode import Params
from lumcp.tools_helpers import (
    toolcode_format_call,
    toolcode_load_from_filepath,
    toolcode_wrap_with_calling_convention,
)
from lumcp.tools_helpers.connection import send_code

_TOOL_CALL = toolcode_wrap_with_calling_convention(toolcode_load_from_filepath(__file__))


def register(mcp: FastMCP) -> None:
    @mcp.tool(
        annotations=ToolAnnotations(
            title="Measure Room for Lighting Plan",
            readOnlyHint=True,
        )
    )
    def lumen_measure_room(
        graph_name: str | None = None,
        ceiling_height: float | None = None,
        raycast_samples: int = 5,
        raycast_distance: float = 50.0,
    ) -> dict[str, object]:
        """
        Read a Lumen Graph's room context, axes and ceiling height for lighting planning.

        Returns the full room length, width and area (pre-inset footprint when available),
        the graph area, the work-plane world frame, and the ceiling height above the work
        plane from vertical raycasts in world +Z. Pass *ceiling_height* (m) to override
        the raycast with a user-provided value. Read-only; does not change the scene.
        """
        p = Params(
            graph_name=graph_name,
            ceiling_height=ceiling_height,
            raycast_samples=raycast_samples,
            raycast_distance=raycast_distance,
        )
        code = toolcode_format_call(_TOOL_CALL, p)
        return send_code(code, strict_json=True)
