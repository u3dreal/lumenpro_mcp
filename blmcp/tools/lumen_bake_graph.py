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
from blmcp.tools.lumen_bake_graph_toolcode import Params
from mcp.server.fastmcp import FastMCP  # pylint: disable=import-error,no-name-in-module
from mcp.types import ToolAnnotations  # pylint: disable=import-error,no-name-in-module

_TOOL_CALL = toolcode_wrap_with_calling_convention(toolcode_load_from_filepath(__file__))


def register(mcp: FastMCP) -> None:
    @mcp.tool(
        annotations=ToolAnnotations(
            title="Bake Lumen Graph",
            destructiveHint=True,
        )
    )
    def lumen_bake_graph(
        object_name: str | None = None,
        cell_size: float | None = None,
        graph_mode: str | None = None,
        bake_samples: int | None = None,
        use_denoising: bool | None = None,
        use_pass_direct: bool | None = None,
        use_pass_indirect: bool | None = None,
        diffuse_bounces: int | None = None,
    ) -> dict[str, object]:
        """
        Re-bake an existing Lumen_Graph (analysis plane).

        Uses the active object by default. Re-runs the Cycles bake and
        refreshes the lux stats stored on the graph. Note: if the graph is in
        MATHPLOTLIB mode, the matplotlib ISO lines are re-rendered
        automatically as part of the bake — no separate update_matplotlib
        call is needed.

        Optional parameters, applied before baking (leave None to keep the
        current setting):
        - cell_size: graph resolution (m); smaller = higher-res texture
        - graph_mode: TEXTURE | MATHPLOTLIB | BARS | VALUES
        - bake_samples: Cycles samples per pixel for the bake
        - use_denoising: enable the OIDN denoise step after baking
        - use_pass_direct / use_pass_indirect: bake light contributions
        - diffuse_bounces: Cycles diffuse bounces (indirect pass)
        """
        p = Params(
            object_name=object_name,
            cell_size=cell_size,
            graph_mode=graph_mode,
            bake_samples=bake_samples,
            use_denoising=use_denoising,
            use_pass_direct=use_pass_direct,
            use_pass_indirect=use_pass_indirect,
            diffuse_bounces=diffuse_bounces,
        )
        code = toolcode_format_call(_TOOL_CALL, p)
        return send_code(code, strict_json=True)
