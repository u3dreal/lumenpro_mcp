.. _ch7:

7. Analysis Planes (Lumen Graph)
================================

A Lumen Graph (also called lightplane / texture grid) is a flat mesh that Lumen Pro converts into an illuminance analysis plane: it bakes the incident light onto an image texture, computes DIN EN 17037-style statistics and visualizes the result on the mesh — as textured values, 3D bars, numeric geometry or matplotlib ISO lines.

Creating an analysis plane
--------------------------

#. Select a flat mesh that will be the analysis surface (the floor of a room, a work plane …). The object must not be a Lumen object yet (no lumen_type).
#. Create the plane: press L → Create Lumen Graph, or use the Create Texture Grid button (N-panel → Lumen Pro → Texture Grids).
#. The object is renamed Lumen_Graph and tagged GRAPH. It is excluded from light transport (no rays bounce off it), receives the Lumen_data_vis material with its baked-image node, and the texture resolution is derived from the graph’s footprint and the cell size: resolution = plane width / cell size per axis.

Creating a graph bakes it immediately — you get the illuminance result right away. The bake runs Cycles with the samples from the Bake Samples preference (default 512) and converts the render to lux using the lumen efficacy preference.

Texture Grid from Faces (click-to-graph)
----------------------------------------

Instead of converting an existing mesh to a graph, you can click faces of a larger mesh (a building floor, a room, …) to create one or more analysis planes directly on the surface. The source mesh is never modified — each graph is a separate new object.

#. Select a mesh (e.g. a room floor). Press L → Texture Grid from Faces, or use the button in the N-panel → Lumen Pro → Texture Grids → boxed section.
#. Hover a face — it glows yellow. Click to select (turns orange). Hold Left Mouse and swipe to paint-select multiple faces.
#. Press N to commit the current selection as a separate grid group (committed groups are shown in teal). You can now select faces for the next grid.
#. Press Right Mouse or Enter — every committed group (plus any remaining selection) becomes its own Lumen_Graph grid, baked and ready, and the modal exits.
#. Esc — cancel and exit without baking.

In the N-panel box you can set:

* Fast Shot — each click immediately creates and bakes a single-face grid (no selection mode).
* Offset — work-plane height above the surface (default 0.001 m to avoid z-fighting).
* Inset — planar border from the selected face boundary (default 0.0). On a horizontal face it creates a distance from walls; on a vertical face a distance from floor and ceiling. It works in world units, including when the source object is scaled, and the source mesh is never modified.
* Hover Filter — controls which faces can be hovered / selected:
* Front-Facing (default) — only faces whose front side faces the camera. Viewing from above this naturally selects only floors, skipping ceilings and walls seen edge-on.
* Floors — only faces that face upward (world +Z).
* All Faces — no filtering (original behaviour).

Tip: The filter uses ray-marching, so it can see through a backfacing ceiling to find the floor behind it — perfect for building analysis from a top-down view.
Display types
-------------

In the N-panel Texture Grids section, Type chooses how the result is drawn:

Texture (default) | Shows the baked illuminance image mapped on the plane.
Mathplotlib | Overlays matplotlib ISO lines / filled contours / grid numbers on the plane. Configure via Colors, Style, Line Width, Levels, Font Size, Grid Size, Mathplot Multiplier.
GEONodes--Bars | Builds true 3D bar geometry from the texture via a Geometry Nodes modifier (Lumen_bars).
GEONodes--Values | Builds numeric value geometry showing the lumen values on the plane (Lumen_Values).

After switching the type, run Update Texture Grid (or the L-key Update Lumen Graph) to rebuild the display. Update Matplotlib refreshes only the ISO lines without re-baking.

Convert to Geometry Nodes
-------------------------

Any existing Lumen graph can be converted to a Geometry Nodes grid. Select the graph and press Convert to Geometry Nodes at the bottom of the N-panel → Lumen Pro → Texture Grids section. The conversion:

* reuses the graph’s Lumen_data_vis material and baked image texture,
* creates a generated float image with Closest interpolation and a resolution based on the grid size and Cell Size when no image exists yet, then bakes the graph first,
* appends the Lumen Texture to Grid Geometry Nodes group from the Lumen Pro asset library when it is not already in the scene,
* adds a Lumen Texture to Grid modifier and sets its Image and Material inputs, reusing the illuminace material or appending it when missing.

The old GEONodes--Bars and GEONodes--Values display types remain available and unchanged. Re-running the conversion reuses the existing modifier and node group.

Statistics & DIN EN 17037
-------------------------

Every bake computes, from the valid pixels of the analysis plane:

* min / max / mean illuminance,
* uniformity ratios min/mean and min/max,
* the percentage of the plane above 100 / 300 / 500 / 750 lx — the building blocks of DIN EN 17037 daylighting assessments.

The bake resolution is controlled by Cell Size — the smaller the cell, the higher the texture resolution (texture width / height = plane size ÷ cell size per axis). The panel shows the resulting Texture size (W × H px) as a read-only readout. The default Graph Cell Size is 0.3 m, which matches the cell size used in the DIN EN 17037 example. To change the resolution later, edit Cell Size and run Update Texture Grid — the texture is re-sized and re-baked automatically, no reset or re-create needed. The values are shown as an on-screen legend / scale bar with the 5-step color ramp once the graph is selected. Global Scale lets you fix a shared min/max range across several graphs so their colors can be compared directly.

Update and clear
----------------

* Update Texture Grid — re-applies the current Cell Size (re-sizing the texture if needed) and re-bakes after you move light-fixtures, geometry or change the cell size.
* Update Matplotlib — re-renders ISO lines from the existing bake at the resolution set by the Mathplot Multiplier.
* Clear Lightplane — removes the graph behaviour, statistics and material (back to a plain mesh).

Note: The bake uses only light already present in the scene. For daylighting analysis add a CIE sky first; for used-in-baking hint check chapter 14 (Bake Samples / lumen efficacy).
