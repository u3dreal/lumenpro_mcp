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
from lumcp.tools.lumen_graph_settings_toolcode import Params
from mcp.server.fastmcp import FastMCP  # pylint: disable=import-error,no-name-in-module
from mcp.types import ToolAnnotations  # pylint: disable=import-error,no-name-in-module

_TOOL_CALL = toolcode_wrap_with_calling_convention(toolcode_load_from_filepath(__file__))


def register(mcp: FastMCP) -> None:
    @mcp.tool(
        annotations=ToolAnnotations(
            title="Configure Lumen Graph Settings",
            readOnlyHint=False,
        )
    )
    def lumen_graph_settings(
        graph_mode: str | None = None,
        cell_size: float | None = None,
        iso_color: str | None = None,
        iso_style: str | None = None,
        iso_line_width: float | None = None,
        iso_levels: int | None = None,
        iso_font_size: int | None = None,
        iso_grid_size: int | None = None,
        mathplot_multiplier: int | None = None,
        use_global_scale: bool | None = None,
        global_scale_min: float | None = None,
        global_scale_max: float | None = None,
        use_pass_direct: bool | None = None,
        use_pass_indirect: bool | None = None,
        diffuse_bounces: int | None = None,
        bake_samples: int | None = None,
        use_denoising: bool | None = None,
        matplotlib_colormap: str | None = None,
        colormap_num_stops: int | None = None,
    ) -> dict[str, object]:
        """
        Read and/or change the Lumen Pro graph settings (N-panel "Texture Grids").

        Any parameter left as None keeps its current value; pass a value to
        change it. Returns the full effective settings after applying.

        - graph_mode: TEXTURE | MATHPLOTLIB | BARS | VALUES
        - iso_style: BLACK_LINES | COLORED_LINES | FILLED_CONTOUR | GRID_NUMBERS
        - iso_color / matplotlib_colormap: matplotlib colormap name (e.g. viridis)
        - bake_samples: Cycles samples per pixel used when baking a graph
        - use_denoising: enable OIDN denoise step during bake
        - use_pass_direct / use_pass_indirect: bake light contributions
        - diffuse_bounces: Cycles diffuse bounces (used when indirect is on)
        """
        p = Params(
            graph_mode=graph_mode,
            cell_size=cell_size,
            iso_color=iso_color,
            iso_style=iso_style,
            iso_line_width=iso_line_width,
            iso_levels=iso_levels,
            iso_font_size=iso_font_size,
            iso_grid_size=iso_grid_size,
            mathplot_multiplier=mathplot_multiplier,
            use_global_scale=use_global_scale,
            global_scale_min=global_scale_min,
            global_scale_max=global_scale_max,
            use_pass_direct=use_pass_direct,
            use_pass_indirect=use_pass_indirect,
            diffuse_bounces=diffuse_bounces,
            bake_samples=bake_samples,
            use_denoising=use_denoising,
            matplotlib_colormap=matplotlib_colormap,
            colormap_num_stops=colormap_num_stops,
        )
        code = toolcode_format_call(_TOOL_CALL, p)
        return send_code(code, strict_json=True)
