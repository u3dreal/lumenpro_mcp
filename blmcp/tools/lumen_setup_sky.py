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
from blmcp.tools.lumen_setup_sky_toolcode import Params
from mcp.server.fastmcp import FastMCP  # pylint: disable=import-error,no-name-in-module
from mcp.types import ToolAnnotations  # pylint: disable=import-error,no-name-in-module

_TOOL_CALL = toolcode_wrap_with_calling_convention(toolcode_load_from_filepath(__file__))


def register(mcp: FastMCP) -> None:
    @mcp.tool(
        annotations=ToolAnnotations(
            title="Setup CIE Sky",
            destructiveHint=True,
        )
    )
    def lumen_setup_sky(
        sky_type: str = "0",
        sun_altitude: float | None = None,
        sun_azimuth: float | None = None,
        dhi: float | None = None,
        dni: float | None = None,
        include_sun: bool = True,
        resolution_preset: str = "MED",
        custom_width: int | None = None,
        custom_height: int | None = None,
    ) -> dict[str, object]:
        """
        Set up or update a CIE sky environment in the current scene's world.

        *sky_type* is 0-16 (0 = Auto Perez 97'). Uses current settings for
        any parameter left as None.
        """
        p = Params(
            sky_type=sky_type,
            sun_altitude=sun_altitude,
            sun_azimuth=sun_azimuth,
            dhi=dhi,
            dni=dni,
            include_sun=include_sun,
            resolution_preset=resolution_preset,
            custom_width=custom_width,
            custom_height=custom_height,
        )
        code = toolcode_format_call(_TOOL_CALL, p)
        return send_code(code, strict_json=True)