.. _ch6:

6. IES Library
==============

The IES library turns a folder of photometric files on your disk into a visual, thumbnail-based browser. You can browse IES / LDT files with a real preview render of their luminous distribution and add, convert or apply a profile in a single click — without touching the file picker for every single light.

Preparing the library
---------------------

#. Open Edit → Preferences → Add-ons → Lumen Pro 2.
#. Set Library Directory to the global folder that stores your IES profiles (the folder is scanned for .ies, .IES, .ldt and .LDT files).

Browsing the library
--------------------

#. In the 3D Viewport open the N-panel (Lumen Pro tab) and expand the Library box. If the folder is empty you’ll see “Choose a Folder” and can point the browser at another directory.
#. The first time you open it, Lumen Pro renders a preview thumbnail of every file in the folder (a small Cycles render of the IES profile) and stores it in a previews subfolder. Depending on the folder size this can take a moment.
#. Use the refresh button (FILE_REFRESH) to re-render previews, e.g. after you added new files to the folder.
#. If the folder has subfolders, a subfolder dropdown appears above the grid — pick one to browse it (the previews folder itself is skipped).
#. The grid shows the thumbnails; hovering shows the parsed file description (manufacturer, lumen, watts, catalog …). Click a thumbnail to select it — the filename is shown below the grid.

Add, Convert or Apply
---------------------

With a profile selected, the Library box offers three actions, depending on your selection:

Add | Creates a new photometric light at the 3D cursor with the selected profile, named after the file. Like chapter 4 imports — Cycles must be active.
Convert | Turns the selected existing Blender light(s) into Lumen Pro lights with the selected profile, keeping their location and name.
Apply | Swaps the photometric file of the active Lumen Pro light to the currently previewed profile — a lightweight update that keeps the existing node setup (shown instead of Convert when the light’s profile differs from the previewed one).

The Use Area Light toggle (below the grid) maps the profile onto an area / luminous surface instead of a point light.

A note on physics: photometric data is captured in spherical format, so mapping it onto a flat area light is an approximation rather than physically exact. The results are nonetheless very close, because Lumen Pro maps the total luminous flux (energy) over the whole emitting area — which makes rendering noticeably more realistic (soft shadows, luminous size of the fixture). The trade-off: for rendered light this behaviour is limited to 90° vertical profiles (Type 90). For vertical Type 180 files an area light is not suitable — Lumen Pro then shows a warning popup (“Area Lights are not suitable for vertical TYPE180 ! May alter Illumination !”) — use a point light for those. Also note that the luminous panel itself only appears in the final render / camera view when its camera visibility is enabled — if the light does not show up on camera, enable its camera visibility in the light’s ray visibility settings.

Instance Light on Mesh
----------------------

The Library panel can turn a mesh into a vertex instancer for a photometric light. The mesh is converted to a wire mesh and the light is parented to it, so one light is placed on every vertex.

#. Select one mesh first, then select a light. The light must be the active object, as with normal Blender parenting.
#. In the Library panel click Instance Selected Light on Mesh.
#. Or select only the mesh and click Instance Library Light on Mesh to create a new light from the selected Library profile first. This path requires Cycles and a selected Library thumbnail.

The operator applies the mesh rotation and scale, keeps the mesh location and pivot, removes all faces while keeping vertices and edges, sets the mesh to Vertices instancing, and moves the light to the mesh origin. The light keeps its world rotation and scale, so its size is not distorted by the mesh transform. The operation is undoable. Lumen Graph meshes cannot be used; the button is disabled when a Lumen Graph is selected, and it is hidden when no mesh is selected.

The L key “Lumen Pro” pie menu
------------------------------

Press L in the 3D Viewport:

* Add from Library — same as the “Add” button, using the currently selected thumbnail.
* Apply from Library — appears when a Lumen Pro light is active whose profile differs from the previewed file.

Tip: Keep your photometric files in the library folder and on the machine with the license — the preview renders are generated on first use. Batched preview generation can take a minute or two on large folders.
