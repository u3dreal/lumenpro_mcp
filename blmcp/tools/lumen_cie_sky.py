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
from blmcp.tools.lumen_cie_sky_toolcode import Params
from mcp.server.fastmcp import FastMCP  # pylint: disable=import-error,no-name-in-module
from mcp.types import ToolAnnotations  # pylint: disable=import-error,no-name-in-module

_TOOL_CALL = toolcode_wrap_with_calling_convention(toolcode_load_from_filepath(__file__))


def register(mcp: FastMCP) -> None:
    @mcp.tool(
        annotations=ToolAnnotations(
            title="Manage CIE Sky",
            destructiveHint=True,
        )
    )
    def lumen_cie_sky(
        action: str = "setup",
        sky_type: str | None = None,
        sun_altitude: float | None = None,
        sun_azimuth: float | None = None,
        dhi: float | None = None,
        dni: float | None = None,
        ground_reflection: float | None = None,
        include_sun: bool | None = None,
        auto_update: bool | None = None,
        resolution_preset: str | None = None,
        custom_width: int | None = None,
        custom_height: int | None = None,
        month: int | None = None,
        day: int | None = None,
        hour: int | None = None,
        enable_accumulation: bool | None = None,
        start_month: int | None = None,
        start_day: int | None = None,
        start_hour: float | None = None,
        end_month: int | None = None,
        end_day: int | None = None,
        end_hour: float | None = None,
        time_step: float | None = None,
    ) -> dict[str, object]:
        """
        Manage the Lumen Pro CIE sky system (N-panel "CIE Sky" box).

        action:
          "setup"      create/update the sky environment + texture from the
                       given parameters (sky_type 0-16, sun, DHI/DNI, ground
                       reflection, resolution). Any None param keeps its value.
          "update"     regenerate the sky texture with current settings only.
          "status"     return the current sky + EPW state without changing anything.
          "select_epw" jump the sky to a specific EPW weather data point by
                       month/day/hour (requires loaded EPW data).
          "accumulate" configure the accumulated sky period (start/end month,
                       day, hour, time_step) and calculate it (requires EPW data).

        Returns the effective sky settings plus the current state (epw_data_loaded,
        ev_d_med, GHI, timestamp info, accumulation info).
        """
        p = Params(
            action=action,
            sky_type=sky_type,
            sun_altitude=sun_altitude,
            sun_azimuth=sun_azimuth,
            dhi=dhi,
            dni=dni,
            ground_reflection=ground_reflection,
            include_sun=include_sun,
            auto_update=auto_update,
            resolution_preset=resolution_preset,
            custom_width=custom_width,
            custom_height=custom_height,
            month=month,
            day=day,
            hour=hour,
            enable_accumulation=enable_accumulation,
            start_month=start_month,
            start_day=start_day,
            start_hour=start_hour,
            end_month=end_month,
            end_day=end_day,
            end_hour=end_hour,
            time_step=time_step,
        )
        code = toolcode_format_call(_TOOL_CALL, p)
        return send_code(code, strict_json=True)
