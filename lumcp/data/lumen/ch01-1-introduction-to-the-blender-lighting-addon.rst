.. _ch1:

1. Introduction to the Blender Lighting Addon
=============================================


.. image:: https://lumenpro.eu/wp-content/uploads/2026/08/hero.jpg
   :alt: Blender lighting addon Lumen Pro 2

Your Pro Tool for handling and analysing Illumination data.

Lumen Pro 2 is a Blender lighting addon for lighting designers, engineers and visualization specialists. It turns Blender & Cycles into a daylight and electric-light analysis environment: import real photometric data (IES / LDT / GLDF), build physically accurate lighting scenes, calculate and visualize illuminance, and export reports — all inside Blender.

What Lumen Pro can do
---------------------

* Photometric lights: Import IES and LDT light profiles, or convert existing Blender lights, and get a real Cycles light that emits exactly according to its candela distribution.
* GLDF / L3D: Import the lighting-industry GLDF product format with geometry, joints, emitters and photometry.
* IES library: Browse a folder of IES/LDT files with thumbnail previews, apply or convert profiles in one click, and instance a selected or library light on mesh vertices as a wire mesh.
* Analysis planes (Lumen Graph): Bake illuminance to any flat mesh, get DIN EN 17037-style statistics and visualize results as textures, bars, values, matplotlib ISO lines or a Geometry Nodes grid.
* Realtime tools: Interactive probe, calculation and iso-contour overlay modes with live viewport feedback and uniformity ratios.
* CIE sky & weather: Physically based CIE standard skies, EPW weather data, accumulated skies and custom sky imports for daylight studies.
* Glazing: Import angle-dependent window optical data (e.g. from LBNL’s WINDOW program) into realistic window materials.
* Compositor legend: Generate color legends for your analysis images right in the compositor.
* Export: A4 matplotlib reports, ISO-line overlays from your render, and per-pixel CSV data of any analysis plane.

Requirements
------------

Software | Blender 5.1 or newer
Render engine | Cycles — required for importing lights, baking and most features
Platforms | Windows x64, macOS (ARM), Linux x64
License | A Lumen Pro license key is required to activate the add-on (see chapter 2).

Note: Lumen Pro is an analysis tool for illumination data. For best results, work in a linear color-managed workflow and render with Cycles.
