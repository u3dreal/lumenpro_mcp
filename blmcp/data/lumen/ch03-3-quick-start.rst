.. _ch3:

3. Quick Start
==============

The goal of this chapter: get a real photometric light into your scene and run a first illuminance analysis — in a few minutes.

#. Open Blender and select Cycles as render engine (render properties → Render Engine). Lumen Pro lights, baking and most tools require Cycles.
#. Make sure the add-on is activated and the license is active (see chapter 2). Blender should have internet access for the license check.
#. Set up a simple scene you can analyze: e.g. add a Plane (Shift+A → Mesh → Plane) for the room floor, and optionally a box for a room.

.. image:: https://lumenpro.eu/wp-content/uploads/2026/08/quiks_start.jpg
   :alt: Quick Start starting point: Cycles render engine and a simple room scene

Figure 3-1 — The starting point: Cycles as render engine and a simple scene to analyze.
Step 1 — Add a photometric light
--------------------------------

There are two ways to add an IES / LDT based light:

* Add menu: Shift+A → Light → Photometric (or GLDF / L3D for GLDF files).
* Lumen Pro tab: in the 3D Viewport open the N-panel (press N), switch to the Lumen Pro tab, and in the Import box click IES / LDT.

Select your .ies, .ldt or .LDT file. The operator asks for a Color Temperature (e.g. 4000K) and a name. Lumen Pro builds a Cycles light that emits exactly according to the file’s candela distribution.

.. image:: https://lumenpro.eu/wp-content/uploads/2026/08/quiks_ies_import.jpg
   :alt: Adding a photometric light from an IES / LDT file

Figure 3-2 — Shift+A → Light → Photometric and pick your .ies / .ldt file.
Step 2 — Place and aim the light
--------------------------------

The light is added at the 3D cursor. Move and rotate it like any Blender light. In the viewport you see an IES mesh gizmo previewing the photometric distribution — it updates live while you move, rotate or scale the light. Scale the light object to change the luminous size.

Step 3 — Inspect the light data
-------------------------------

Select the light and switch to the Light properties (lightbulb icon). The Lumen Pro panel shows:

.. image:: https://lumenpro.eu/wp-content/uploads/2026/08/quiks-light_data.png
   :alt: Lumen Pro panel with the photometric data of the light

Figure 3-3 — Select the light → Light properties: the Lumen Pro data panel with the photometric profile.
* lumens, temperature (Blackbody, editable in Kelvin),
* IES data summary — name, photometric type, lamps, total lumens, candela values, watts, efficacy,
* a preview of the polar diagram / profile.

Step 4 — Run a first analysis
-----------------------------

#. Select a flat mesh that will be the analysis surface (e.g. the floor plane).
#. Press L and choose Create Lumen Graph — Lumen Pro converts the mesh into a texture grid and bakes the illuminance automatically.

.. image:: https://lumenpro.eu/wp-content/uploads/2026/08/quiks-texture-grid.jpg
   :alt: Lumen Graph analysis plane baked as an illuminance texture grid

Figure 3-4 — Select the floor, press L → Create Lumen Graph: the plane is baked into an illuminance texture grid.
ISO lines, curves and the realtime (RT) modes are covered in their own chapters later in this manual.

Note: If the object list in the pie menu doesn’t show, make sure you have a mesh selected (not the light). The pie menu only offers Create Lumen Graph and Create Lumen RT Grid for meshes that are not yet a Lumen object.
