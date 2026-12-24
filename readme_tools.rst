#####
Tools
#####

The tools exposed by the MCP server.

..
   Generated from the tool doc-strings by ``make readme_update``.
   Do not edit the listing between the sentinels below by hand.

.. BEGIN TOOL LISTING

``execute_blender_code``
   Execute Python code in the connected Blender instance.

``execute_blender_code_for_cli``
   Execute Python code in a background Blender process.

``get_blendfile_summary_datablocks``
   Return a summary of the blend file: data-block counts, active workspace,
   and render engine.

``get_blendfile_summary_datablocks_for_cli``
   Return a data-block summary by opening *blend_file* in background
   Blender.

``get_blendfile_summary_missing_files``
   Report external file references that are missing from disk (images,
   libraries, fonts, sounds, movie clips, caches, sequences).

``get_blendfile_summary_missing_files_for_cli``
   Report missing file references by opening *blend_file* in background
   Blender.

``get_blendfile_summary_of_linked_libraries``
   Return a tree of directly and indirectly linked library files.

``get_blendfile_summary_of_linked_libraries_for_cli``
   Return linked-library info by opening *blend_file* in background
   Blender.

``get_blendfile_summary_path_info``
   Simple/fast access to the blend file's path, save status, age, and
   backups.

``get_blendfile_summary_path_info_for_cli``
   Return path info by opening *blend_file* in background Blender.

``get_blendfile_summary_usage_guess``
   Guess the primary use-cases of the current blend file (scored 0-100 with
   certainty).

``get_blendfile_summary_usage_guess_for_cli``
   Guess use-cases by opening *blend_file* in background Blender.

``get_object_detail_summary``
   Return a structured summary of the object identified by *name*.

``get_objects_summary``
   Return the scene's collection hierarchy and their objects.

``get_python_api_docs``
   Return the Blender Python API docs for *identifier*, or list modules
   matching a trailing-``*`` discovery pattern.

``get_screenshot_of_area_as_image``
   Take a screenshot of a single Blender area and return it as a PNG image.

``get_screenshot_of_window_as_image``
   Take a screenshot of the entire Blender window and return it as a PNG
   image.

``get_screenshot_of_window_as_json``
   Return a JSON description of the Blender window layout, areas, active
   object, and selection.

``jump_to_tab_by_name``
   Switch the active workspace tab to *name*.

``jump_to_tab_by_space_type``
   Switch to a workspace whose main area matches *space_type*.

``jump_to_view3d_object_by_name``
   Move the 3D viewport to focus on an object by *name*.

``jump_to_view3d_object_data_by_name``
   Move the 3D viewport to the object whose data block matches *name*.

``lumen_apply_glazing``
   Import LBNL WINDOW glazing report data into a material's float curves.

``lumen_bake_graph``
   Re-bake an existing Lumen_Graph (analysis plane).

``lumen_cie_sky``
   Manage the Lumen Pro CIE sky system (N-panel "CIE Sky" box).

``lumen_clear_graph``
   Clear a Lumen_Graph back to a plain mesh.

``lumen_create_graph``
   Convert an existing flat mesh into a Lumen_Graph (analysis plane) and
   bake it.

``lumen_export_report``
   Generate an A4 illuminance report (PNG or PDF) for a Lumen_Graph.

``lumen_get_graph_stats``
   Return min/mean/max lux, uniformity (min/mean, min/max) and percent of
   pixels above 100/300/500/750 lux for a Lumen_Graph.

``lumen_graph_settings``
   Read and/or change the Lumen Pro graph settings (N-panel "Texture
   Grids").

``lumen_library_manage``
   Manage the Lumen Pro IES library (N-panel Library box).

``lumen_light_info``
   Inspect a photometric (Lumen Pro) light object.

``lumen_list_graphs``
   List all Lumen_Graph (analysis plane) objects in the scene with their
   lux stats.

``lumen_load_epw``
   Import an EPW weather file into the Lumen CIE sky system.

``lumen_measure_room``
   Read a Lumen Graph's room context, axes and ceiling height for lighting
   planning.

``lumen_parent_light_to_mesh``
   Parent a photometric light to a mesh and instance it on all mesh
   vertices. The mesh faces are removed, leaving a wire mesh, and the mesh
   object is set to vertex instancing (VERTS).

``lumen_place_ies_light``
   Add or re-profile a photometric (IES/LDT) light, covering the Lumen Pro
   Import and Library panels.

``lumen_plan_lighting``
   Plan a preliminary luminaire layout with the lumen method (no Blender
   changes).

``lumen_update_matplotlib``
   Re-render the matplotlib ISO-line overlay on a Lumen_Graph.

``render_thumbnail_to_path``
   Render a small, low-quality thumbnail to *output_path* (temporarily
   overrides settings).

``render_viewport_to_path``
   Render the current scene to *output_path* using current render settings.

``search_api_docs``
   Full-text search over the bundled Blender Python API reference.

``search_lumen_docs``
   Full-text search over the bundled Lumen Pro manual.

``search_manual_docs``
   Full-text search over the bundled Blender user manual.

.. END TOOL LISTING
