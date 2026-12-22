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
from lumcp.tools.lumen_place_ies_light_toolcode import Params
from mcp.server.fastmcp import FastMCP  # pylint: disable=import-error,no-name-in-module
from mcp.types import ToolAnnotations  # pylint: disable=import-error,no-name-in-module

_TOOL_CALL = toolcode_wrap_with_calling_convention(toolcode_load_from_filepath(__file__))


def register(mcp: FastMCP) -> None:
    @mcp.tool(
        annotations=ToolAnnotations(
            title="Place IES / LDT Light",
            destructiveHint=True,
        )
    )
    def lumen_place_ies_light(
        source: str = "file",
        filepath: str | None = None,
        library_dir: str | None = None,
        library_subdir: str | None = None,
        library_file: str | None = None,
        library_search: str | None = None,
        action: str = "add",
        target_objects: list[str] | None = None,
        location: list[float] | None = None,
        rotation: list[float] | None = None,
        color_temp: int = 4000,
        use_area: bool = False,
        light_name: str | None = None,
    ) -> dict[str, object]:
        """
        Add or re-profile a photometric (IES/LDT) light, covering the Lumen Pro
        Import and Library panels.

        source="file": import from an IES/LDT file on disk (filepath).
        source="library": pick from the IES library. Use library_dir to set a
        new library folder (persists in preferences), library_subdir to switch
        subfolder ("root" for the root), and library_file (exact name) or
        library_search (substring) to select the profile.

        action="add" places a new light at location (default: 3D cursor).
        action="apply" re-profiles existing lumen light(s) given by
        target_objects, keeping their placement.

        Luminous flux comes from the IES/LDT file itself; colour temperature
        may be overridden via color_temp. use_area maps the profile onto an
        area light instead of a point light. Returns the created/affected light
        name(s) and the current library state.
        """
        p = Params(
            source=source,
            filepath=filepath,
            library_dir=library_dir,
            library_subdir=library_subdir,
            library_file=library_file,
            library_search=library_search,
            action=action,
            target_objects=target_objects,
            location=location,
            rotation=rotation,
            color_temp=color_temp,
            use_area=use_area,
            light_name=light_name,
        )
        code = toolcode_format_call(_TOOL_CALL, p)
        return send_code(code, strict_json=True)
