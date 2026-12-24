# SPDX-FileCopyrightText: 2026 Blender Authors
#
# SPDX-License-Identifier: GPL-3.0-or-later

"""
Checks that the MCP server exposes the expected tool listing.
"""

__all__ = ()

import asyncio
import os
import sys
import unittest

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

# Root of the repository.
_REPO_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Complete expected tool listing.
# When a tool is added, changed, or removed this must be updated.
# Run with `--update` to regenerate from a live server query.

# BEGIN: EXPECTED_TOOLS
EXPECTED_TOOLS = [
    {
        "name": "execute_blender_code",
        "description": "\n"
"        Execute Python code in the connected Blender instance.\n"
"\n"
"        The code runs in Blender's Python environment with full access to ``bpy``.\n"
"        To return data, assign a JSON-serialisable dict to a variable named ``result``.\n"
"        Deferred completion via ``check_is_finished`` is only supported by the\n"
"        interactive addon server, and is rejected in background mode.\n"
"        ",
        "inputSchema": {
            "properties": {
                "code": {
                    "title": "Code",
                    "type": "string"
                }
            },
            "required": [
                "code"
            ],
            "title": "execute_blender_codeArguments",
            "type": "object"
        }
    },
    {
        "name": "execute_blender_code_for_cli",
        "description": "\n"
"        Execute Python code in a background Blender process.\n"
"\n"
"        Opens *blend_file* with ``blender --background`` and runs *code*.\n"
"        Assign a dict to ``result`` to return data.\n"
"        ",
        "inputSchema": {
            "properties": {
                "blend_file": {
                    "title": "Blend File",
                    "type": "string"
                },
                "code": {
                    "title": "Code",
                    "type": "string"
                }
            },
            "required": [
                "blend_file",
                "code"
            ],
            "title": "execute_blender_code_for_cliArguments",
            "type": "object"
        }
    },
    {
        "name": "get_blendfile_summary_datablocks",
        "description": "\n"
"        Return a summary of the blend file: data-block counts, active workspace, and render engine.\n"
"        ",
        "inputSchema": {
            "properties": {},
            "title": "get_blendfile_summary_datablocksArguments",
            "type": "object"
        }
    },
    {
        "name": "get_blendfile_summary_datablocks_for_cli",
        "description": "\n"
"        Return a data-block summary by opening *blend_file* in background Blender.\n"
"        ",
        "inputSchema": {
            "properties": {
                "blend_file": {
                    "title": "Blend File",
                    "type": "string"
                }
            },
            "required": [
                "blend_file"
            ],
            "title": "get_blendfile_summary_datablocks_for_cliArguments",
            "type": "object"
        }
    },
    {
        "name": "get_blendfile_summary_missing_files",
        "description": "\n"
"        Report external file references that are missing from disk\n"
"        (images, libraries, fonts, sounds, movie clips, caches, sequences).\n"
"        ",
        "inputSchema": {
            "properties": {},
            "title": "get_blendfile_summary_missing_filesArguments",
            "type": "object"
        }
    },
    {
        "name": "get_blendfile_summary_missing_files_for_cli",
        "description": "\n"
"        Report missing file references by opening *blend_file* in background Blender.\n"
"        ",
        "inputSchema": {
            "properties": {
                "blend_file": {
                    "title": "Blend File",
                    "type": "string"
                }
            },
            "required": [
                "blend_file"
            ],
            "title": "get_blendfile_summary_missing_files_for_cliArguments",
            "type": "object"
        }
    },
    {
        "name": "get_blendfile_summary_of_linked_libraries",
        "description": "\n"
"        Return a tree of directly and indirectly linked library files.\n"
"        ",
        "inputSchema": {
            "properties": {},
            "title": "get_blendfile_summary_of_linked_librariesArguments",
            "type": "object"
        }
    },
    {
        "name": "get_blendfile_summary_of_linked_libraries_for_cli",
        "description": "\n"
"        Return linked-library info by opening *blend_file* in background Blender.\n"
"        ",
        "inputSchema": {
            "properties": {
                "blend_file": {
                    "title": "Blend File",
                    "type": "string"
                }
            },
            "required": [
                "blend_file"
            ],
            "title": "get_blendfile_summary_of_linked_libraries_for_cliArguments",
            "type": "object"
        }
    },
    {
        "name": "get_blendfile_summary_path_info",
        "description": "\n"
"        Simple/fast access to the blend file's path, save status, age, and backups.\n"
"        ",
        "inputSchema": {
            "properties": {},
            "title": "get_blendfile_summary_path_infoArguments",
            "type": "object"
        }
    },
    {
        "name": "get_blendfile_summary_path_info_for_cli",
        "description": "\n"
"        Return path info by opening *blend_file* in background Blender.\n"
"        ",
        "inputSchema": {
            "properties": {
                "blend_file": {
                    "title": "Blend File",
                    "type": "string"
                }
            },
            "required": [
                "blend_file"
            ],
            "title": "get_blendfile_summary_path_info_for_cliArguments",
            "type": "object"
        }
    },
    {
        "name": "get_blendfile_summary_usage_guess",
        "description": "\n"
"        Guess the primary use-cases of the current blend file (scored 0-100 with certainty).\n"
"        ",
        "inputSchema": {
            "properties": {},
            "title": "get_blendfile_summary_usage_guessArguments",
            "type": "object"
        }
    },
    {
        "name": "get_blendfile_summary_usage_guess_for_cli",
        "description": "\n"
"        Guess use-cases by opening *blend_file* in background Blender.\n"
"        ",
        "inputSchema": {
            "properties": {
                "blend_file": {
                    "title": "Blend File",
                    "type": "string"
                }
            },
            "required": [
                "blend_file"
            ],
            "title": "get_blendfile_summary_usage_guess_for_cliArguments",
            "type": "object"
        }
    },
    {
        "name": "get_object_detail_summary",
        "description": "\n"
"        Return a structured summary of the object identified by *name*.\n"
"\n"
"        Includes type, transforms, parent, children, modifiers, constraints,\n"
"        materials, visibility, data-block name, and collections.\n"
"        ",
        "inputSchema": {
            "properties": {
                "name": {
                    "title": "Name",
                    "type": "string"
                }
            },
            "required": [
                "name"
            ],
            "title": "get_object_detail_summaryArguments",
            "type": "object"
        }
    },
    {
        "name": "get_objects_summary",
        "description": "\n"
"        Return the scene's collection hierarchy and their objects.\n"
"\n"
"        Each collection lists its objects (name, type, parent, data name,\n"
"        selection, visibility) and nested child collections.\n"
"        ",
        "inputSchema": {
            "properties": {},
            "title": "get_objects_summaryArguments",
            "type": "object"
        }
    },
    {
        "name": "get_python_api_docs",
        "description": "\n"
"        Return the Blender Python API docs for *identifier*, or list\n"
"        modules matching a trailing-``*`` discovery pattern.\n"
"\n"
"        *identifier* should be a fully-qualified Python name (e.g.\n"
"        ``bpy.app`` or ``bpy.types.Scene.frame_current``).\n"
"        The trailing-``*`` forms are supported as discovery entry-points:\n"
"\n"
"        - ``*`` enumerates the top-level modules (``bpy``, ``bmesh``,\n"
"          ``mathutils``, ``gpu``, ...).\n"
"        - ``X.*`` enumerates the direct-child identifiers under the\n"
"          *X* namespace (``bpy.*`` -> ``bpy.app``, ``bpy.context``, ...).\n"
"\n"
"        Both return a ``namespace`` response even when ``X.rst`` would\n"
"        otherwise resolve to ``exact``; the ``.*`` form lets an agent\n"
"        force the child listing.\n"
"\n"
"        The response always carries ``kind``, ``found``, and ``identifier``.\n"
"        The remaining keys depend on ``kind``:\n"
"\n"
"        - ``\"exact\"`` (``found=True``): ``<identifier>.rst`` was read.\n"
"          Extra keys: ``content`` (RST text), ``examples``. When the\n"
"          file exceeds 32 KB, ``content`` is replaced with a dot-point\n"
"          summary of the file's top-level definitions (prefixed by a\n"
"          header noting the truncation) and ``examples`` is empty -\n"
"          re-query individual members for their rendered blocks.\n"
"        - ``\"namespace\"`` (``found=True``):\n"
"          no ``<identifier>.rst`` but ``<identifier>.<child>.rst`` siblings exist.\n"
"          Extra key: ``submodules`` (list of child identifiers).\n"
"        - ``\"definition\"`` (``found=True``):\n"
"          *identifier* is defined inside a parent RST\n"
"          (e.g. ``bpy.props.IntProperty`` lives in ``bpy.props.rst``).\n"
"          Extra keys: ``content`` (rendered block), ``examples``.\n"
"        - ``\"partial\"`` (``found=False``):\n"
"          the parent RST was located but the trailing component isn't defined in it.\n"
"          Extra keys:\n"
"          - ``parent`` the identifier whose RST was loaded.\n"
"          - ``available`` top-level definitions in that RST.\n"
"          - ``submodules`` sibling identifiers ``<parent>.<child>`` with their own RSTs,\n"
"            filtered to those whose last component contains every character of the missing tail.\n"
"\n"
"          For a toctree landing page like ``bpy.types`` ``available`` is empty and ``submodules``\n"
"          is the near-miss list; for a self-contained module like ``bpy.props`` it's the reverse.\n"
"        - ``\"suggestions\"`` (``found=False``):\n"
"          no direct match, but *identifier* appears as a component of other files.\n"
"          Extra key: ``suggestions`` (list of full identifiers).\n"
"        - ``\"missing\"`` (``found=False``): nothing matched.\n"
"\n"
"        ``examples`` (present on the ``exact`` and ``definition`` kinds)\n"
"        is a list of ``{path, content}`` entries referenced from this documentation.\n"
"        ",
        "inputSchema": {
            "properties": {
                "identifier": {
                    "title": "Identifier",
                    "type": "string"
                }
            },
            "required": [
                "identifier"
            ],
            "title": "get_python_api_docsArguments",
            "type": "object"
        }
    },
    {
        "name": "get_screenshot_of_area_as_image",
        "description": "\n"
"        Take a screenshot of a single Blender area and return it as a PNG image.\n"
"\n"
"        *area_ui_type* matches the area's ``ui_type``.\n"
"\n"
"        *size_limit_in_bytes* caps the image size in bytes.\n"
"        Zero (the default) uses the MCP message size limit.\n"
"        ",
        "inputSchema": {
            "properties": {
                "area_ui_type": {
                    "enum": [
                        "VIEW_3D",
                        "IMAGE_EDITOR",
                        "UV",
                        "ShaderNodeTree",
                        "CompositorNodeTree",
                        "GeometryNodeTree",
                        "TextureNodeTree",
                        "SEQUENCE_EDITOR",
                        "CLIP_EDITOR",
                        "DOPESHEET_EDITOR",
                        "GRAPH_EDITOR",
                        "NLA_EDITOR",
                        "TEXT_EDITOR",
                        "CONSOLE",
                        "INFO",
                        "TOPBAR",
                        "STATUSBAR",
                        "OUTLINER",
                        "PROPERTIES",
                        "FILE_BROWSER",
                        "SPREADSHEET",
                        "PREFERENCES"
                    ],
                    "title": "Area Ui Type",
                    "type": "string"
                },
                "size_limit_in_bytes": {
                    "default": 0,
                    "title": "Size Limit In Bytes",
                    "type": "integer"
                }
            },
            "required": [
                "area_ui_type"
            ],
            "title": "get_screenshot_of_area_as_imageArguments",
            "type": "object"
        }
    },
    {
        "name": "get_screenshot_of_window_as_image",
        "description": "\n"
"        Take a screenshot of the entire Blender window and return it as a PNG image.\n"
"\n"
"        *size_limit_in_bytes* caps the image size in bytes.\n"
"        Zero (the default) uses the MCP message size limit.\n"
"        ",
        "inputSchema": {
            "properties": {
                "size_limit_in_bytes": {
                    "default": 0,
                    "title": "Size Limit In Bytes",
                    "type": "integer"
                }
            },
            "title": "get_screenshot_of_window_as_imageArguments",
            "type": "object"
        }
    },
    {
        "name": "get_screenshot_of_window_as_json",
        "description": "\n"
"        Return a JSON description of the Blender window layout, areas, active object, and selection.\n"
"        ",
        "inputSchema": {
            "properties": {},
            "title": "get_screenshot_of_window_as_jsonArguments",
            "type": "object"
        }
    },
    {
        "name": "jump_to_tab_by_name",
        "description": "\n"
"        Switch the active workspace tab to *name*.\n"
"        ",
        "inputSchema": {
            "properties": {
                "name": {
                    "title": "Name",
                    "type": "string"
                }
            },
            "required": [
                "name"
            ],
            "title": "jump_to_tab_by_nameArguments",
            "type": "object"
        }
    },
    {
        "name": "jump_to_tab_by_space_type",
        "description": "\n"
"        Switch to a workspace whose main area matches *space_type*.\n"
"\n"
"        If *allow_edits* is True and no matching workspace exists, a new one\n"
"        is created by duplicating the current workspace.\n"
"        ",
        "inputSchema": {
            "properties": {
                "space_type": {
                    "title": "Space Type",
                    "type": "string"
                },
                "allow_edits": {
                    "default": False,
                    "title": "Allow Edits",
                    "type": "boolean"
                }
            },
            "required": [
                "space_type"
            ],
            "title": "jump_to_tab_by_space_typeArguments",
            "type": "object"
        }
    },
    {
        "name": "jump_to_view3d_object_by_name",
        "description": "\n"
"        Move the 3D viewport to focus on an object by *name*.\n"
"\n"
"        If *allow_edits* is True the object may be un-hidden and its\n"
"        collections enabled to make it visible.\n"
"        ",
        "inputSchema": {
            "properties": {
                "name": {
                    "title": "Name",
                    "type": "string"
                },
                "allow_edits": {
                    "default": False,
                    "title": "Allow Edits",
                    "type": "boolean"
                }
            },
            "required": [
                "name"
            ],
            "title": "jump_to_view3d_object_by_nameArguments",
            "type": "object"
        }
    },
    {
        "name": "jump_to_view3d_object_data_by_name",
        "description": "\n"
"        Move the 3D viewport to the object whose data block matches *name*.\n"
"\n"
"        If *allow_edits* is True the object may be un-hidden and its\n"
"        collections enabled to make it visible.\n"
"        ",
        "inputSchema": {
            "properties": {
                "name": {
                    "title": "Name",
                    "type": "string"
                },
                "allow_edits": {
                    "default": False,
                    "title": "Allow Edits",
                    "type": "boolean"
                }
            },
            "required": [
                "name"
            ],
            "title": "jump_to_view3d_object_data_by_nameArguments",
            "type": "object"
        }
    },
    {
        "name": "lumen_apply_glazing",
        "description": "\n"
"        Import LBNL WINDOW glazing report data into a material's float curves.\n"
"\n"
"        The material must already have the required Tvis/Rfvis/Rbvis curves.\n"
"        ",
        "inputSchema": {
            "properties": {
                "material_name": {
                    "title": "Material Name",
                    "type": "string"
                },
                "filepath": {
                    "title": "Filepath",
                    "type": "string"
                }
            },
            "required": [
                "material_name",
                "filepath"
            ],
            "title": "lumen_apply_glazingArguments",
            "type": "object"
        }
    },
    {
        "name": "lumen_bake_graph",
        "description": "\n"
"        Re-bake an existing Lumen_Graph (analysis plane).\n"
"\n"
"        Uses the active object by default. Re-runs the Cycles bake and\n"
"        refreshes the lux stats stored on the graph. Note: if the graph is in\n"
"        MATHPLOTLIB mode, the matplotlib ISO lines are re-rendered\n"
"        automatically as part of the bake - no separate update_matplotlib\n"
"        call is needed.\n"
"\n"
"        Optional parameters, applied before baking (leave None to keep the\n"
"        current setting):\n"
"        - cell_size: graph resolution (m); smaller = higher-res texture\n"
"        - graph_mode: TEXTURE | MATHPLOTLIB | BARS | VALUES\n"
"        - bake_samples: Cycles samples per pixel for the bake\n"
"        - use_denoising: enable the OIDN denoise step after baking\n"
"        - use_pass_direct / use_pass_indirect: bake light contributions\n"
"        - diffuse_bounces: Cycles diffuse bounces (indirect pass)\n"
"        ",
        "inputSchema": {
            "properties": {
                "object_name": {
                    "anyOf": [
                        {
                            "type": "string"
                        },
                        {
                            "type": "null"
                        }
                    ],
                    "default": None,
                    "title": "Object Name"
                },
                "cell_size": {
                    "anyOf": [
                        {
                            "type": "number"
                        },
                        {
                            "type": "null"
                        }
                    ],
                    "default": None,
                    "title": "Cell Size"
                },
                "graph_mode": {
                    "anyOf": [
                        {
                            "type": "string"
                        },
                        {
                            "type": "null"
                        }
                    ],
                    "default": None,
                    "title": "Graph Mode"
                },
                "bake_samples": {
                    "anyOf": [
                        {
                            "type": "integer"
                        },
                        {
                            "type": "null"
                        }
                    ],
                    "default": None,
                    "title": "Bake Samples"
                },
                "use_denoising": {
                    "anyOf": [
                        {
                            "type": "boolean"
                        },
                        {
                            "type": "null"
                        }
                    ],
                    "default": None,
                    "title": "Use Denoising"
                },
                "use_pass_direct": {
                    "anyOf": [
                        {
                            "type": "boolean"
                        },
                        {
                            "type": "null"
                        }
                    ],
                    "default": None,
                    "title": "Use Pass Direct"
                },
                "use_pass_indirect": {
                    "anyOf": [
                        {
                            "type": "boolean"
                        },
                        {
                            "type": "null"
                        }
                    ],
                    "default": None,
                    "title": "Use Pass Indirect"
                },
                "diffuse_bounces": {
                    "anyOf": [
                        {
                            "type": "integer"
                        },
                        {
                            "type": "null"
                        }
                    ],
                    "default": None,
                    "title": "Diffuse Bounces"
                }
            },
            "title": "lumen_bake_graphArguments",
            "type": "object"
        }
    },
    {
        "name": "lumen_cie_sky",
        "description": "\n"
"        Manage the Lumen Pro CIE sky system (N-panel \"CIE Sky\" box).\n"
"\n"
"        action:\n"
"          \"setup\"      create/update the sky environment + texture from the\n"
"                       given parameters (sky_type 0-16, sun, DHI/DNI, ground\n"
"                       reflection, resolution). Any None param keeps its value.\n"
"          \"update\"     regenerate the sky texture with current settings only.\n"
"          \"status\"     return the current sky + EPW state without changing anything.\n"
"          \"select_epw\" jump the sky to a specific EPW weather data point by\n"
"                       month/day/hour (requires loaded EPW data).\n"
"          \"accumulate\" configure the accumulated sky period (start/end month,\n"
"                       day, hour, time_step) and calculate it (requires EPW data).\n"
"\n"
"        Returns the effective sky settings plus the current state (epw_data_loaded,\n"
"        ev_d_med, GHI, timestamp info, accumulation info).\n"
"        ",
        "inputSchema": {
            "properties": {
                "action": {
                    "default": "setup",
                    "title": "Action",
                    "type": "string"
                },
                "sky_type": {
                    "anyOf": [
                        {
                            "type": "string"
                        },
                        {
                            "type": "null"
                        }
                    ],
                    "default": None,
                    "title": "Sky Type"
                },
                "sun_altitude": {
                    "anyOf": [
                        {
                            "type": "number"
                        },
                        {
                            "type": "null"
                        }
                    ],
                    "default": None,
                    "title": "Sun Altitude"
                },
                "sun_azimuth": {
                    "anyOf": [
                        {
                            "type": "number"
                        },
                        {
                            "type": "null"
                        }
                    ],
                    "default": None,
                    "title": "Sun Azimuth"
                },
                "dhi": {
                    "anyOf": [
                        {
                            "type": "number"
                        },
                        {
                            "type": "null"
                        }
                    ],
                    "default": None,
                    "title": "Dhi"
                },
                "dni": {
                    "anyOf": [
                        {
                            "type": "number"
                        },
                        {
                            "type": "null"
                        }
                    ],
                    "default": None,
                    "title": "Dni"
                },
                "ground_reflection": {
                    "anyOf": [
                        {
                            "type": "number"
                        },
                        {
                            "type": "null"
                        }
                    ],
                    "default": None,
                    "title": "Ground Reflection"
                },
                "include_sun": {
                    "anyOf": [
                        {
                            "type": "boolean"
                        },
                        {
                            "type": "null"
                        }
                    ],
                    "default": None,
                    "title": "Include Sun"
                },
                "auto_update": {
                    "anyOf": [
                        {
                            "type": "boolean"
                        },
                        {
                            "type": "null"
                        }
                    ],
                    "default": None,
                    "title": "Auto Update"
                },
                "resolution_preset": {
                    "anyOf": [
                        {
                            "type": "string"
                        },
                        {
                            "type": "null"
                        }
                    ],
                    "default": None,
                    "title": "Resolution Preset"
                },
                "custom_width": {
                    "anyOf": [
                        {
                            "type": "integer"
                        },
                        {
                            "type": "null"
                        }
                    ],
                    "default": None,
                    "title": "Custom Width"
                },
                "custom_height": {
                    "anyOf": [
                        {
                            "type": "integer"
                        },
                        {
                            "type": "null"
                        }
                    ],
                    "default": None,
                    "title": "Custom Height"
                },
                "month": {
                    "anyOf": [
                        {
                            "type": "integer"
                        },
                        {
                            "type": "null"
                        }
                    ],
                    "default": None,
                    "title": "Month"
                },
                "day": {
                    "anyOf": [
                        {
                            "type": "integer"
                        },
                        {
                            "type": "null"
                        }
                    ],
                    "default": None,
                    "title": "Day"
                },
                "hour": {
                    "anyOf": [
                        {
                            "type": "integer"
                        },
                        {
                            "type": "null"
                        }
                    ],
                    "default": None,
                    "title": "Hour"
                },
                "enable_accumulation": {
                    "anyOf": [
                        {
                            "type": "boolean"
                        },
                        {
                            "type": "null"
                        }
                    ],
                    "default": None,
                    "title": "Enable Accumulation"
                },
                "start_month": {
                    "anyOf": [
                        {
                            "type": "integer"
                        },
                        {
                            "type": "null"
                        }
                    ],
                    "default": None,
                    "title": "Start Month"
                },
                "start_day": {
                    "anyOf": [
                        {
                            "type": "integer"
                        },
                        {
                            "type": "null"
                        }
                    ],
                    "default": None,
                    "title": "Start Day"
                },
                "start_hour": {
                    "anyOf": [
                        {
                            "type": "number"
                        },
                        {
                            "type": "null"
                        }
                    ],
                    "default": None,
                    "title": "Start Hour"
                },
                "end_month": {
                    "anyOf": [
                        {
                            "type": "integer"
                        },
                        {
                            "type": "null"
                        }
                    ],
                    "default": None,
                    "title": "End Month"
                },
                "end_day": {
                    "anyOf": [
                        {
                            "type": "integer"
                        },
                        {
                            "type": "null"
                        }
                    ],
                    "default": None,
                    "title": "End Day"
                },
                "end_hour": {
                    "anyOf": [
                        {
                            "type": "number"
                        },
                        {
                            "type": "null"
                        }
                    ],
                    "default": None,
                    "title": "End Hour"
                },
                "time_step": {
                    "anyOf": [
                        {
                            "type": "number"
                        },
                        {
                            "type": "null"
                        }
                    ],
                    "default": None,
                    "title": "Time Step"
                }
            },
            "title": "lumen_cie_skyArguments",
            "type": "object"
        }
    },
    {
        "name": "lumen_clear_graph",
        "description": "\n"
"        Clear a Lumen_Graph back to a plain mesh.\n"
"\n"
"        Uses the active object by default. Removes the lumen_type tag, the\n"
"        stored lux statistics, the Lumen_data_vis material and any geometry\n"
"        nodes modifiers (bars / values), leaving the raw mesh untouched.\n"
"        ",
        "inputSchema": {
            "properties": {
                "object_name": {
                    "anyOf": [
                        {
                            "type": "string"
                        },
                        {
                            "type": "null"
                        }
                    ],
                    "default": None,
                    "title": "Object Name"
                }
            },
            "title": "lumen_clear_graphArguments",
            "type": "object"
        }
    },
    {
        "name": "lumen_create_graph",
        "description": "\n"
"        Convert an existing flat mesh into a Lumen_Graph (analysis plane) and bake it.\n"
"\n"
"        Uses the active object by default. *graph_mode* is one of\n"
"        TEXTURE | MATHPLOTLIB | BARS | VALUES. Returns the graph and its lux stats.\n"
"        ",
        "inputSchema": {
            "properties": {
                "object_name": {
                    "anyOf": [
                        {
                            "type": "string"
                        },
                        {
                            "type": "null"
                        }
                    ],
                    "default": None,
                    "title": "Object Name"
                },
                "cell_size": {
                    "anyOf": [
                        {
                            "type": "number"
                        },
                        {
                            "type": "null"
                        }
                    ],
                    "default": None,
                    "title": "Cell Size"
                },
                "graph_mode": {
                    "anyOf": [
                        {
                            "type": "string"
                        },
                        {
                            "type": "null"
                        }
                    ],
                    "default": None,
                    "title": "Graph Mode"
                }
            },
            "title": "lumen_create_graphArguments",
            "type": "object"
        }
    },
    {
        "name": "lumen_export_report",
        "description": "\n"
"        Generate an A4 illuminance report (PNG or PDF) for a Lumen_Graph.\n"
"\n"
"        Uses the active graph object by default.\n"
"        ",
        "inputSchema": {
            "properties": {
                "object_name": {
                    "anyOf": [
                        {
                            "type": "string"
                        },
                        {
                            "type": "null"
                        }
                    ],
                    "default": None,
                    "title": "Object Name"
                },
                "filepath": {
                    "default": "lumen_report",
                    "title": "Filepath",
                    "type": "string"
                },
                "file_format": {
                    "default": "PNG",
                    "title": "File Format",
                    "type": "string"
                }
            },
            "title": "lumen_export_reportArguments",
            "type": "object"
        }
    },
    {
        "name": "lumen_get_graph_stats",
        "description": "\n"
"        Return min/mean/max lux, uniformity (min/mean, min/max) and\n"
"        percent of pixels above 100/300/500/750 lux for a Lumen_Graph.\n"
"\n"
"        Uses the active object by default.\n"
"        ",
        "inputSchema": {
            "properties": {
                "object_name": {
                    "anyOf": [
                        {
                            "type": "string"
                        },
                        {
                            "type": "null"
                        }
                    ],
                    "default": None,
                    "title": "Object Name"
                }
            },
            "title": "lumen_get_graph_statsArguments",
            "type": "object"
        }
    },
    {
        "name": "lumen_graph_settings",
        "description": "\n"
"        Read and/or change the Lumen Pro graph settings (N-panel \"Texture Grids\").\n"
"\n"
"        Any parameter left as None keeps its current value; pass a value to\n"
"        change it. Returns the full effective settings after applying.\n"
"\n"
"        - graph_mode: TEXTURE | MATHPLOTLIB | BARS | VALUES\n"
"        - iso_style: BLACK_LINES | COLORED_LINES | FILLED_CONTOUR | GRID_NUMBERS\n"
"        - iso_color / matplotlib_colormap: matplotlib colormap name (e.g. viridis)\n"
"        - bake_samples: Cycles samples per pixel used when baking a graph\n"
"        - use_denoising: enable OIDN denoise step during bake\n"
"        - use_pass_direct / use_pass_indirect: bake light contributions\n"
"        - diffuse_bounces: Cycles diffuse bounces (used when indirect is on)\n"
"        ",
        "inputSchema": {
            "properties": {
                "graph_mode": {
                    "anyOf": [
                        {
                            "type": "string"
                        },
                        {
                            "type": "null"
                        }
                    ],
                    "default": None,
                    "title": "Graph Mode"
                },
                "cell_size": {
                    "anyOf": [
                        {
                            "type": "number"
                        },
                        {
                            "type": "null"
                        }
                    ],
                    "default": None,
                    "title": "Cell Size"
                },
                "iso_color": {
                    "anyOf": [
                        {
                            "type": "string"
                        },
                        {
                            "type": "null"
                        }
                    ],
                    "default": None,
                    "title": "Iso Color"
                },
                "iso_style": {
                    "anyOf": [
                        {
                            "type": "string"
                        },
                        {
                            "type": "null"
                        }
                    ],
                    "default": None,
                    "title": "Iso Style"
                },
                "iso_line_width": {
                    "anyOf": [
                        {
                            "type": "number"
                        },
                        {
                            "type": "null"
                        }
                    ],
                    "default": None,
                    "title": "Iso Line Width"
                },
                "iso_levels": {
                    "anyOf": [
                        {
                            "type": "integer"
                        },
                        {
                            "type": "null"
                        }
                    ],
                    "default": None,
                    "title": "Iso Levels"
                },
                "iso_font_size": {
                    "anyOf": [
                        {
                            "type": "integer"
                        },
                        {
                            "type": "null"
                        }
                    ],
                    "default": None,
                    "title": "Iso Font Size"
                },
                "iso_grid_size": {
                    "anyOf": [
                        {
                            "type": "integer"
                        },
                        {
                            "type": "null"
                        }
                    ],
                    "default": None,
                    "title": "Iso Grid Size"
                },
                "mathplot_multiplier": {
                    "anyOf": [
                        {
                            "type": "integer"
                        },
                        {
                            "type": "null"
                        }
                    ],
                    "default": None,
                    "title": "Mathplot Multiplier"
                },
                "use_global_scale": {
                    "anyOf": [
                        {
                            "type": "boolean"
                        },
                        {
                            "type": "null"
                        }
                    ],
                    "default": None,
                    "title": "Use Global Scale"
                },
                "global_scale_min": {
                    "anyOf": [
                        {
                            "type": "number"
                        },
                        {
                            "type": "null"
                        }
                    ],
                    "default": None,
                    "title": "Global Scale Min"
                },
                "global_scale_max": {
                    "anyOf": [
                        {
                            "type": "number"
                        },
                        {
                            "type": "null"
                        }
                    ],
                    "default": None,
                    "title": "Global Scale Max"
                },
                "use_pass_direct": {
                    "anyOf": [
                        {
                            "type": "boolean"
                        },
                        {
                            "type": "null"
                        }
                    ],
                    "default": None,
                    "title": "Use Pass Direct"
                },
                "use_pass_indirect": {
                    "anyOf": [
                        {
                            "type": "boolean"
                        },
                        {
                            "type": "null"
                        }
                    ],
                    "default": None,
                    "title": "Use Pass Indirect"
                },
                "diffuse_bounces": {
                    "anyOf": [
                        {
                            "type": "integer"
                        },
                        {
                            "type": "null"
                        }
                    ],
                    "default": None,
                    "title": "Diffuse Bounces"
                },
                "bake_samples": {
                    "anyOf": [
                        {
                            "type": "integer"
                        },
                        {
                            "type": "null"
                        }
                    ],
                    "default": None,
                    "title": "Bake Samples"
                },
                "use_denoising": {
                    "anyOf": [
                        {
                            "type": "boolean"
                        },
                        {
                            "type": "null"
                        }
                    ],
                    "default": None,
                    "title": "Use Denoising"
                },
                "matplotlib_colormap": {
                    "anyOf": [
                        {
                            "type": "string"
                        },
                        {
                            "type": "null"
                        }
                    ],
                    "default": None,
                    "title": "Matplotlib Colormap"
                },
                "colormap_num_stops": {
                    "anyOf": [
                        {
                            "type": "integer"
                        },
                        {
                            "type": "null"
                        }
                    ],
                    "default": None,
                    "title": "Colormap Num Stops"
                }
            },
            "title": "lumen_graph_settingsArguments",
            "type": "object"
        }
    },
    {
        "name": "lumen_library_manage",
        "description": "\n"
"        Manage the Lumen Pro IES library (N-panel Library box).\n"
"\n"
"        action:\n"
"          \"list\"        list profiles in the library (optionally filter by search).\n"
"          \"set_folder\"  set the library folder (requires folder), then list it.\n"
"          \"browse\"      switch subfolder (subdir, \"root\" for the root), then list.\n"
"          \"refresh\"     re-render all preview thumbnails for the current folder.\n"
"          \"select\"      select a profile by exact filename in the library grid.\n"
"          \"add\"         create a new photometric light from the selected profile.\n"
"          \"apply\"       re-profile existing lumen light(s) (target_objects) with\n"
"                        the selected profile, keeping their placement.\n"
"          \"convert\"     convert existing Blender light(s) (target_objects) into\n"
"                        Lumen lights with the selected profile.\n"
"\n"
"        Returns the library state: dir, subdir, subdirs, selected profile and the\n"
"        profile list (filename + parsed metadata). Add/apply/convert also return\n"
"        the affected light names.\n"
"        ",
        "inputSchema": {
            "properties": {
                "action": {
                    "default": "list",
                    "title": "Action",
                    "type": "string"
                },
                "folder": {
                    "anyOf": [
                        {
                            "type": "string"
                        },
                        {
                            "type": "null"
                        }
                    ],
                    "default": None,
                    "title": "Folder"
                },
                "subdir": {
                    "anyOf": [
                        {
                            "type": "string"
                        },
                        {
                            "type": "null"
                        }
                    ],
                    "default": None,
                    "title": "Subdir"
                },
                "search": {
                    "anyOf": [
                        {
                            "type": "string"
                        },
                        {
                            "type": "null"
                        }
                    ],
                    "default": None,
                    "title": "Search"
                },
                "refresh": {
                    "default": False,
                    "title": "Refresh",
                    "type": "boolean"
                },
                "profile": {
                    "anyOf": [
                        {
                            "type": "string"
                        },
                        {
                            "type": "null"
                        }
                    ],
                    "default": None,
                    "title": "Profile"
                },
                "target_objects": {
                    "anyOf": [
                        {
                            "items": {
                                "type": "string"
                            },
                            "type": "array"
                        },
                        {
                            "type": "null"
                        }
                    ],
                    "default": None,
                    "title": "Target Objects"
                },
                "color_temp": {
                    "default": 4000,
                    "title": "Color Temp",
                    "type": "integer"
                },
                "use_area": {
                    "default": False,
                    "title": "Use Area",
                    "type": "boolean"
                },
                "location": {
                    "anyOf": [
                        {
                            "items": {
                                "type": "number"
                            },
                            "type": "array"
                        },
                        {
                            "type": "null"
                        }
                    ],
                    "default": None,
                    "title": "Location"
                }
            },
            "title": "lumen_library_manageArguments",
            "type": "object"
        }
    },
    {
        "name": "lumen_light_info",
        "description": "\n"
"        Inspect a photometric (Lumen Pro) light object.\n"
"\n"
"        Returns the object transforms, light type, the IES profile metadata\n"
"        (ies_name, file version, lumens, lamps, candela, angles, temperature)\n"
"        and a summary of the node-tree wiring (IES / Blackbody / Group nodes).\n"
"\n"
"        name defaults to the active object. Pass an explicit object name to\n"
"        inspect any light. Returns an error if the object is not a Lumen light.\n"
"        ",
        "inputSchema": {
            "properties": {
                "name": {
                    "anyOf": [
                        {
                            "type": "string"
                        },
                        {
                            "type": "null"
                        }
                    ],
                    "default": None,
                    "title": "Name"
                }
            },
            "title": "lumen_light_infoArguments",
            "type": "object"
        }
    },
    {
        "name": "lumen_list_graphs",
        "description": "\n"
"        List all Lumen_Graph (analysis plane) objects in the scene with their lux stats.\n"
"        ",
        "inputSchema": {
            "properties": {},
            "title": "lumen_list_graphsArguments",
            "type": "object"
        }
    },
    {
        "name": "lumen_load_epw",
        "description": "\n"
"        Import an EPW weather file into the Lumen CIE sky system.\n"
"        ",
        "inputSchema": {
            "properties": {
                "filepath": {
                    "title": "Filepath",
                    "type": "string"
                }
            },
            "required": [
                "filepath"
            ],
            "title": "lumen_load_epwArguments",
            "type": "object"
        }
    },
    {
        "name": "lumen_measure_room",
        "description": "\n"
"        Read a Lumen Graph's room context, axes and ceiling height for lighting planning.\n"
"\n"
"        Returns the full room length, width and area (pre-inset footprint when available),\n"
"        the graph area, the work-plane world frame, and the ceiling height above the work\n"
"        plane from vertical raycasts in world +Z. Pass *ceiling_height* (m) to override\n"
"        the raycast with a user-provided value. Read-only; does not change the scene.\n"
"        ",
        "inputSchema": {
            "properties": {
                "graph_name": {
                    "anyOf": [
                        {
                            "type": "string"
                        },
                        {
                            "type": "null"
                        }
                    ],
                    "default": None,
                    "title": "Graph Name"
                },
                "ceiling_height": {
                    "anyOf": [
                        {
                            "type": "number"
                        },
                        {
                            "type": "null"
                        }
                    ],
                    "default": None,
                    "title": "Ceiling Height"
                },
                "raycast_samples": {
                    "default": 5,
                    "title": "Raycast Samples",
                    "type": "integer"
                },
                "raycast_distance": {
                    "default": 50.0,
                    "title": "Raycast Distance",
                    "type": "number"
                }
            },
            "title": "lumen_measure_roomArguments",
            "type": "object"
        }
    },
    {
        "name": "lumen_parent_light_to_mesh",
        "description": "\n"
"        Parent a photometric light to a mesh and instance it on all mesh\n"
"        vertices. The mesh faces are removed, leaving a wire mesh, and the\n"
"        mesh object is set to vertex instancing (VERTS).\n"
"\n"
"        Provide mesh_object or select exactly one mesh. If light_object is\n"
"        given, or exactly one light is selected, that light is used and moved\n"
"        to the mesh origin. Otherwise the current Lumen Library profile is\n"
"        used; library_dir / library_subdir / library_file / library_search can\n"
"        select the profile.\n"
"\n"
"        The mesh rotation and scale are applied before parenting. The light\n"
"        keeps its world rotation and scale. Lumen graph meshes are rejected.\n"
"        ",
        "inputSchema": {
            "properties": {
                "mesh_object": {
                    "anyOf": [
                        {
                            "type": "string"
                        },
                        {
                            "type": "null"
                        }
                    ],
                    "default": None,
                    "title": "Mesh Object"
                },
                "light_object": {
                    "anyOf": [
                        {
                            "type": "string"
                        },
                        {
                            "type": "null"
                        }
                    ],
                    "default": None,
                    "title": "Light Object"
                },
                "library_dir": {
                    "anyOf": [
                        {
                            "type": "string"
                        },
                        {
                            "type": "null"
                        }
                    ],
                    "default": None,
                    "title": "Library Dir"
                },
                "library_subdir": {
                    "anyOf": [
                        {
                            "type": "string"
                        },
                        {
                            "type": "null"
                        }
                    ],
                    "default": None,
                    "title": "Library Subdir"
                },
                "library_file": {
                    "anyOf": [
                        {
                            "type": "string"
                        },
                        {
                            "type": "null"
                        }
                    ],
                    "default": None,
                    "title": "Library File"
                },
                "library_search": {
                    "anyOf": [
                        {
                            "type": "string"
                        },
                        {
                            "type": "null"
                        }
                    ],
                    "default": None,
                    "title": "Library Search"
                },
                "use_area": {
                    "default": False,
                    "title": "Use Area",
                    "type": "boolean"
                }
            },
            "title": "lumen_parent_light_to_meshArguments",
            "type": "object"
        }
    },
    {
        "name": "lumen_place_ies_light",
        "description": "\n"
"        Add or re-profile a photometric (IES/LDT) light, covering the Lumen Pro\n"
"        Import and Library panels.\n"
"\n"
"        source=\"file\": import from an IES/LDT file on disk (filepath).\n"
"        source=\"library\": pick from the IES library. Use library_dir to set a\n"
"        new library folder (persists in preferences), library_subdir to switch\n"
"        subfolder (\"root\" for the root), and library_file (exact name) or\n"
"        library_search (substring) to select the profile.\n"
"\n"
"        action=\"add\" places a new light at location (default: 3D cursor).\n"
"        action=\"apply\" re-profiles existing lumen light(s) given by\n"
"        target_objects, keeping their placement.\n"
"\n"
"        Luminous flux comes from the IES/LDT file itself; colour temperature\n"
"        may be overridden via color_temp. use_area maps the profile onto an\n"
"        area light instead of a point light. Returns the created/affected light\n"
"        name(s) and the current library state.\n"
"        ",
        "inputSchema": {
            "properties": {
                "source": {
                    "default": "file",
                    "title": "Source",
                    "type": "string"
                },
                "filepath": {
                    "anyOf": [
                        {
                            "type": "string"
                        },
                        {
                            "type": "null"
                        }
                    ],
                    "default": None,
                    "title": "Filepath"
                },
                "library_dir": {
                    "anyOf": [
                        {
                            "type": "string"
                        },
                        {
                            "type": "null"
                        }
                    ],
                    "default": None,
                    "title": "Library Dir"
                },
                "library_subdir": {
                    "anyOf": [
                        {
                            "type": "string"
                        },
                        {
                            "type": "null"
                        }
                    ],
                    "default": None,
                    "title": "Library Subdir"
                },
                "library_file": {
                    "anyOf": [
                        {
                            "type": "string"
                        },
                        {
                            "type": "null"
                        }
                    ],
                    "default": None,
                    "title": "Library File"
                },
                "library_search": {
                    "anyOf": [
                        {
                            "type": "string"
                        },
                        {
                            "type": "null"
                        }
                    ],
                    "default": None,
                    "title": "Library Search"
                },
                "action": {
                    "default": "add",
                    "title": "Action",
                    "type": "string"
                },
                "target_objects": {
                    "anyOf": [
                        {
                            "items": {
                                "type": "string"
                            },
                            "type": "array"
                        },
                        {
                            "type": "null"
                        }
                    ],
                    "default": None,
                    "title": "Target Objects"
                },
                "location": {
                    "anyOf": [
                        {
                            "items": {
                                "type": "number"
                            },
                            "type": "array"
                        },
                        {
                            "type": "null"
                        }
                    ],
                    "default": None,
                    "title": "Location"
                },
                "rotation": {
                    "anyOf": [
                        {
                            "items": {
                                "type": "number"
                            },
                            "type": "array"
                        },
                        {
                            "type": "null"
                        }
                    ],
                    "default": None,
                    "title": "Rotation"
                },
                "color_temp": {
                    "default": 4000,
                    "title": "Color Temp",
                    "type": "integer"
                },
                "use_area": {
                    "default": False,
                    "title": "Use Area",
                    "type": "boolean"
                },
                "light_name": {
                    "anyOf": [
                        {
                            "type": "string"
                        },
                        {
                            "type": "null"
                        }
                    ],
                    "default": None,
                    "title": "Light Name"
                }
            },
            "title": "lumen_place_ies_lightArguments",
            "type": "object"
        }
    },
    {
        "name": "lumen_plan_lighting",
        "description": "\n"
"        Plan a preliminary luminaire layout with the lumen method (no Blender changes).\n"
"\n"
"        Inputs are in metres and lux. *mounting_height* is the distance from the work\n"
"        plane to the luminaire mounting plane. *ceiling_clearance* lowers world\n"
"        positions below that mounting plane (default 0.05 m) so lights do not sit\n"
"        inside the ceiling when ceiling height is used as mounting height. Set it to\n"
"        0 for exact mounting-plane positions. *room_length* and *room_width* define\n"
"        the rectangular layout grid. *room_area* defaults to length*width; pass the\n"
"        measured full room area for a non-rectangular room. Pass *utilization_factor*\n"
"        (UF/CU) and *spacing_ratio* (S/H) from manufacturer data when available;\n"
"        otherwise they are estimated and flagged in warnings. *max_spacing* overrides\n"
"        *spacing_ratio*. Optional *room_origin*, *room_axis_u*, *room_axis_v* and\n"
"        *normal* (from lumen_measure_room's frame) produce world positions for\n"
"        lumen_place_ies_light. Returns count, spacing, predicted mean lux, room UV\n"
"        positions and optional world positions. Uniformity and standard compliance\n"
"        must still be checked by baking a Lumen Graph. Lumen Pro lights already apply\n"
"        the maintenance factor; do not multiply lumens by MF again.\n"
"        ",
        "inputSchema": {
            "properties": {
                "target_lux": {
                    "title": "Target Lux",
                    "type": "number"
                },
                "lumens_per_luminaire": {
                    "title": "Lumens Per Luminaire",
                    "type": "number"
                },
                "room_length": {
                    "title": "Room Length",
                    "type": "number"
                },
                "room_width": {
                    "title": "Room Width",
                    "type": "number"
                },
                "mounting_height": {
                    "title": "Mounting Height",
                    "type": "number"
                },
                "ceiling_clearance": {
                    "default": 0.05,
                    "title": "Ceiling Clearance",
                    "type": "number"
                },
                "room_area": {
                    "anyOf": [
                        {
                            "type": "number"
                        },
                        {
                            "type": "null"
                        }
                    ],
                    "default": None,
                    "title": "Room Area"
                },
                "utilization_factor": {
                    "anyOf": [
                        {
                            "type": "number"
                        },
                        {
                            "type": "null"
                        }
                    ],
                    "default": None,
                    "title": "Utilization Factor"
                },
                "spacing_ratio": {
                    "anyOf": [
                        {
                            "type": "number"
                        },
                        {
                            "type": "null"
                        }
                    ],
                    "default": None,
                    "title": "Spacing Ratio"
                },
                "max_spacing": {
                    "anyOf": [
                        {
                            "type": "number"
                        },
                        {
                            "type": "null"
                        }
                    ],
                    "default": None,
                    "title": "Max Spacing"
                },
                "ceiling_reflectance": {
                    "default": 0.7,
                    "title": "Ceiling Reflectance",
                    "type": "number"
                },
                "wall_reflectance": {
                    "default": 0.5,
                    "title": "Wall Reflectance",
                    "type": "number"
                },
                "floor_reflectance": {
                    "default": 0.2,
                    "title": "Floor Reflectance",
                    "type": "number"
                },
                "target_uniformity": {
                    "anyOf": [
                        {
                            "type": "number"
                        },
                        {
                            "type": "null"
                        }
                    ],
                    "default": None,
                    "title": "Target Uniformity"
                },
                "room_origin": {
                    "anyOf": [
                        {
                            "items": {
                                "type": "number"
                            },
                            "type": "array"
                        },
                        {
                            "type": "null"
                        }
                    ],
                    "default": None,
                    "title": "Room Origin"
                },
                "room_axis_u": {
                    "anyOf": [
                        {
                            "items": {
                                "type": "number"
                            },
                            "type": "array"
                        },
                        {
                            "type": "null"
                        }
                    ],
                    "default": None,
                    "title": "Room Axis U"
                },
                "room_axis_v": {
                    "anyOf": [
                        {
                            "items": {
                                "type": "number"
                            },
                            "type": "array"
                        },
                        {
                            "type": "null"
                        }
                    ],
                    "default": None,
                    "title": "Room Axis V"
                },
                "normal": {
                    "anyOf": [
                        {
                            "items": {
                                "type": "number"
                            },
                            "type": "array"
                        },
                        {
                            "type": "null"
                        }
                    ],
                    "default": None,
                    "title": "Normal"
                }
            },
            "required": [
                "target_lux",
                "lumens_per_luminaire",
                "room_length",
                "room_width",
                "mounting_height"
            ],
            "title": "lumen_plan_lightingArguments",
            "type": "object"
        }
    },
    {
        "name": "lumen_update_matplotlib",
        "description": "\n"
"        Re-render the matplotlib ISO-line overlay on a Lumen_Graph.\n"
"\n"
"        The graph must be in MATHPLOTLIB mode (set via lumen_graph_settings).\n"
"        Optionally change iso_color before rendering. Uses the active object\n"
"        by default. Does not re-bake - only re-draws the ISO lines.\n"
"        ",
        "inputSchema": {
            "properties": {
                "object_name": {
                    "anyOf": [
                        {
                            "type": "string"
                        },
                        {
                            "type": "null"
                        }
                    ],
                    "default": None,
                    "title": "Object Name"
                },
                "iso_color": {
                    "anyOf": [
                        {
                            "type": "string"
                        },
                        {
                            "type": "null"
                        }
                    ],
                    "default": None,
                    "title": "Iso Color"
                }
            },
            "title": "lumen_update_matplotlibArguments",
            "type": "object"
        }
    },
    {
        "name": "render_thumbnail_to_path",
        "description": "\n"
"        Render a small, low-quality thumbnail to *output_path* (temporarily overrides settings).\n"
"        ",
        "inputSchema": {
            "properties": {
                "output_path": {
                    "title": "Output Path",
                    "type": "string"
                }
            },
            "required": [
                "output_path"
            ],
            "title": "render_thumbnail_to_pathArguments",
            "type": "object"
        }
    },
    {
        "name": "render_viewport_to_path",
        "description": "\n"
"        Render the current scene to *output_path* using current render settings.\n"
"        ",
        "inputSchema": {
            "properties": {
                "output_path": {
                    "title": "Output Path",
                    "type": "string"
                }
            },
            "required": [
                "output_path"
            ],
            "title": "render_viewport_to_pathArguments",
            "type": "object"
        }
    },
    {
        "name": "search_api_docs",
        "description": "\n"
"Full-text search over the bundled Blender Python API reference.\n"
"\n"
"Returns a ranked list of hits. Each hit has:\n"
"\n"
"- ``path``: file path relative to the bundled docs.\n"
"- ``text``: the matching paragraph plus ``context``\n"
"  paragraphs on either side.\n"
"- ``breadcrumb``: the section path containing the hit\n"
"  (``Section > Sub-section > ...``).\n"
"- ``index``: the hit's position in the result list.\n"
"- ``score``: a relevance score; higher is better.\n"
"\n"
"The query is tokenised on whitespace and matched\n"
"case-insensitively. Every token must appear somewhere in\n"
"the paragraph body, the file path, or an enclosing section\n"
"title - in any order. Common English stop-words (``the``,\n"
"``a``, ``how``, ``to``, ...) are dropped, so natural\n"
"phrasings like ``\"how to bake\"`` work as expected. Regular\n"
"expressions are not supported.\n"
"\n"
"Use ``context`` to pull more surrounding paragraphs into\n"
"each hit (symmetric, default 0). Use ``index`` with the\n"
"position of a previous hit (same query) to get that hit\n"
"alone with its text widened to its enclosing section.\n"
"\n"
"Read-only; consults bundled RST files only.\n",
        "inputSchema": {
            "properties": {
                "query": {
                    "title": "Query",
                    "type": "string"
                },
                "max_results": {
                    "default": 20,
                    "title": "Max Results",
                    "type": "integer"
                },
                "context": {
                    "default": 0,
                    "title": "Context",
                    "type": "integer"
                },
                "index": {
                    "anyOf": [
                        {
                            "type": "integer"
                        },
                        {
                            "type": "null"
                        }
                    ],
                    "default": None,
                    "title": "Index"
                }
            },
            "required": [
                "query"
            ],
            "title": "search_api_docsArguments",
            "type": "object"
        }
    },
    {
        "name": "search_lumen_docs",
        "description": "\n"
"Full-text search over the bundled Blender Lumen Pro manual.\n"
"\n"
"Returns a ranked list of hits. Each hit has:\n"
"\n"
"- ``path``: file path relative to the bundled docs.\n"
"- ``text``: the matching paragraph plus ``context``\n"
"  paragraphs on either side.\n"
"- ``breadcrumb``: the section path containing the hit\n"
"  (``Section > Sub-section > ...``).\n"
"- ``index``: the hit's position in the result list.\n"
"- ``score``: a relevance score; higher is better.\n"
"\n"
"The query is tokenised on whitespace and matched\n"
"case-insensitively. Every token must appear somewhere in\n"
"the paragraph body, the file path, or an enclosing section\n"
"title - in any order. Common English stop-words (``the``,\n"
"``a``, ``how``, ``to``, ...) are dropped, so natural\n"
"phrasings like ``\"how to bake\"`` work as expected. Regular\n"
"expressions are not supported.\n"
"\n"
"Use ``context`` to pull more surrounding paragraphs into\n"
"each hit (symmetric, default 0). Use ``index`` with the\n"
"position of a previous hit (same query) to get that hit\n"
"alone with its text widened to its enclosing section.\n"
"\n"
"Read-only; consults bundled RST files only.\n",
        "inputSchema": {
            "properties": {
                "query": {
                    "title": "Query",
                    "type": "string"
                },
                "max_results": {
                    "default": 20,
                    "title": "Max Results",
                    "type": "integer"
                },
                "context": {
                    "default": 0,
                    "title": "Context",
                    "type": "integer"
                },
                "index": {
                    "anyOf": [
                        {
                            "type": "integer"
                        },
                        {
                            "type": "null"
                        }
                    ],
                    "default": None,
                    "title": "Index"
                }
            },
            "required": [
                "query"
            ],
            "title": "search_lumen_docsArguments",
            "type": "object"
        }
    },
    {
        "name": "search_manual_docs",
        "description": "\n"
"Full-text search over the bundled Blender user manual.\n"
"\n"
"Returns a ranked list of hits. Each hit has:\n"
"\n"
"- ``path``: file path relative to the bundled docs.\n"
"- ``text``: the matching paragraph plus ``context``\n"
"  paragraphs on either side.\n"
"- ``breadcrumb``: the section path containing the hit\n"
"  (``Section > Sub-section > ...``).\n"
"- ``index``: the hit's position in the result list.\n"
"- ``score``: a relevance score; higher is better.\n"
"\n"
"The query is tokenised on whitespace and matched\n"
"case-insensitively. Every token must appear somewhere in\n"
"the paragraph body, the file path, or an enclosing section\n"
"title - in any order. Common English stop-words (``the``,\n"
"``a``, ``how``, ``to``, ...) are dropped, so natural\n"
"phrasings like ``\"how to bake\"`` work as expected. Regular\n"
"expressions are not supported.\n"
"\n"
"Use ``context`` to pull more surrounding paragraphs into\n"
"each hit (symmetric, default 0). Use ``index`` with the\n"
"position of a previous hit (same query) to get that hit\n"
"alone with its text widened to its enclosing section.\n"
"\n"
"Read-only; consults bundled RST files only.\n",
        "inputSchema": {
            "properties": {
                "query": {
                    "title": "Query",
                    "type": "string"
                },
                "max_results": {
                    "default": 20,
                    "title": "Max Results",
                    "type": "integer"
                },
                "context": {
                    "default": 0,
                    "title": "Context",
                    "type": "integer"
                },
                "index": {
                    "anyOf": [
                        {
                            "type": "integer"
                        },
                        {
                            "type": "null"
                        }
                    ],
                    "default": None,
                    "title": "Index"
                }
            },
            "required": [
                "query"
            ],
            "title": "search_manual_docsArguments",
            "type": "object"
        }
    }
]
# END: EXPECTED_TOOLS


def _list_tools() -> list[dict[str, object]]:
    """
    Starts the MCP server and returns the full tool listing.
    """

    # Async is required because the MCP client SDK is async-only.
    async def _run() -> list[dict[str, object]]:
        env = os.environ.copy()
        env["PYTHONPATH"] = _REPO_DIR
        params = StdioServerParameters(
            command=sys.executable,
            args=["-m", "lumcp"],
            env=env,
        )
        async with stdio_client(params) as (read, write):
            async with ClientSession(read, write) as session:
                await session.initialize()
                result = await session.list_tools()
                return [
                    {
                        "name": t.name,
                        "description": t.description,
                        "inputSchema": t.inputSchema,
                    }
                    for t in result.tools
                ]

    return asyncio.run(_run())


class TestToolListing(unittest.TestCase):
    """
    Checks that the live tool listing matches the frozen snapshot.
    """

    _tools: list[dict[str, object]]

    @classmethod
    def setUpClass(cls) -> None:
        cls._tools = _list_tools()

    def test_tools_match_expected(self) -> None:
        """
        Checks that the live tool listing exactly matches ``EXPECTED_TOOLS``.
        """
        self.assertEqual(self._tools, EXPECTED_TOOLS)


def _update_expected_tools() -> None:
    """
    Re-generates the ``EXPECTED_TOOLS`` block from a live server query.
    """
    import json
    import subprocess

    filepath = os.path.abspath(__file__)
    with open(filepath, "r", encoding="utf-8") as fh:
        source = fh.read()
    begin = source.index("# BEGIN: EXPECTED_TOOLS\n") + len("# BEGIN: EXPECTED_TOOLS\n")
    end = source.index("# END: EXPECTED_TOOLS\n")
    formatted = json.dumps(_list_tools(), indent=4)
    formatted = (
        formatted.replace(": true", ": True")
        .replace(": false", ": False")
        .replace(": null", ": None")
    )
    formatted = formatted.replace("\\n", '\\n"\n"')
    # Also handles the `\n"` case (no trailing empty string).
    formatted = formatted.replace('\\n"\n""', '\\n"')
    formatted = "EXPECTED_TOOLS = " + formatted + "\n"
    with open(filepath, "w", encoding="utf-8") as fh:
        fh.write(source[:begin] + formatted + source[end:])
    subprocess.check_call(["autopep8", "--in-place", filepath])


if __name__ == "__main__":
    if "--update" in sys.argv:
        sys.argv.remove("--update")
        _update_expected_tools()
    else:
        unittest.main()
