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
from blmcp.tools.lumen_library_manage_toolcode import Params
from mcp.server.fastmcp import FastMCP  # pylint: disable=import-error,no-name-in-module
from mcp.types import ToolAnnotations  # pylint: disable=import-error,no-name-in-module

_TOOL_CALL = toolcode_wrap_with_calling_convention(toolcode_load_from_filepath(__file__))


def register(mcp: FastMCP) -> None:
    @mcp.tool(
        annotations=ToolAnnotations(
            title="Manage IES Library",
            readOnlyHint=False,
        )
    )
    def lumen_library_manage(
        action: str = "list",
        folder: str | None = None,
        subdir: str | None = None,
        search: str | None = None,
        refresh: bool = False,
        profile: str | None = None,
        target_objects: list[str] | None = None,
        color_temp: int = 4000,
        use_area: bool = False,
        location: list[float] | None = None,
    ) -> dict[str, object]:
        """
        Manage the Lumen Pro IES library (N-panel Library box).

        action:
          "list"        list profiles in the library (optionally filter by search).
          "set_folder"  set the library folder (requires folder), then list it.
          "browse"      switch subfolder (subdir, "root" for the root), then list.
          "refresh"     re-render all preview thumbnails for the current folder.
          "select"      select a profile by exact filename in the library grid.
          "add"         create a new photometric light from the selected profile.
          "apply"       re-profile existing lumen light(s) (target_objects) with
                        the selected profile, keeping their placement.
          "convert"     convert existing Blender light(s) (target_objects) into
                        Lumen lights with the selected profile.

        Returns the library state: dir, subdir, subdirs, selected profile and the
        profile list (filename + parsed metadata). Add/apply/convert also return
        the affected light names.
        """
        p = Params(
            action=action,
            folder=folder,
            subdir=subdir,
            search=search,
            refresh=refresh,
            profile=profile,
            target_objects=target_objects,
            color_temp=color_temp,
            use_area=use_area,
            location=location,
        )
        code = toolcode_format_call(_TOOL_CALL, p)
        return send_code(code, strict_json=True)
