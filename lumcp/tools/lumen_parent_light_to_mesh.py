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
from lumcp.tools.lumen_parent_light_to_mesh_toolcode import Params
from mcp.server.fastmcp import FastMCP  # pylint: disable=import-error,no-name-in-module
from mcp.types import ToolAnnotations  # pylint: disable=import-error,no-name-in-module

_TOOL_CALL = toolcode_wrap_with_calling_convention(toolcode_load_from_filepath(__file__))


def register(mcp: FastMCP) -> None:
    @mcp.tool(
        annotations=ToolAnnotations(
            title="Instance Light on Mesh",
            destructiveHint=True,
        )
    )
    def lumen_parent_light_to_mesh(
        mesh_object: str | None = None,
        light_object: str | None = None,
        library_dir: str | None = None,
        library_subdir: str | None = None,
        library_file: str | None = None,
        library_search: str | None = None,
        use_area: bool = False,
    ) -> dict[str, object]:
        """
        Parent a photometric light to a mesh and instance it on all mesh
        vertices. The mesh faces are removed, leaving a wire mesh, and the
        mesh object is set to vertex instancing (VERTS).

        Provide mesh_object or select exactly one mesh. If light_object is
        given, or exactly one light is selected, that light is used and moved
        to the mesh origin. Otherwise the current Lumen Library profile is
        used; library_dir / library_subdir / library_file / library_search can
        select the profile.

        The mesh rotation and scale are applied before parenting. The light
        keeps its world rotation and scale. Lumen graph meshes are rejected.
        """
        p = Params(
            mesh_object=mesh_object,
            light_object=light_object,
            library_dir=library_dir,
            library_subdir=library_subdir,
            library_file=library_file,
            library_search=library_search,
            use_area=use_area,
        )
        code = toolcode_format_call(_TOOL_CALL, p)
        return send_code(code, strict_json=True)
