.. _ch8:

8. Realtime Tools
=================

The realtime (“RT”) tools compute illuminance live in the viewport while you work. They only act on Cycles Rendered shading — activating a mode switches the viewport to Rendered and snaps cursor placement to faces. Everything is local and does not change your scene data (probes are empties you can delete anytime).

RT Probe mode
-------------

#. Activate Rendered shading (or press L and toggle Lumen RT Mode in the pie menu).
#. Hold Ctrl+Alt and release the left mouse button on the surface you want to measure — a probe empty (Lumen_RT_Probe) is placed exactly at the clicked point on the surface, with its arrow oriented along the face normal (so the value label floats above the surface, following its slope).
#. Each frame Lumen Pro samples one pixel under the probe and displays the value next to it, plus min / max / mean and uniformity edges on the whole line of probes.
#. While RT mode is active you can also grab a probe (G) and hold Ctrl to snap it onto another face — it is placed on the surface and its arrow automatically aligns to that face’s normal, so the value label keeps floating above the surface, following its slope.
#. Set the displayed unit in the N-panel RT box: W/m² (irradiance), Lux, cd/m² (luminance), Footcandles or Daylight Factor (%).
#. Adjust Font Size, Min Size (empty height floor) and Size Multi (height scaling of probes) while Hide Label / Show Label toggles the numeric readout.
#. Save the view with Save RT Screenshot (N-panel → RT box at the bottom, or the L-pie menu): it opens a file browser and saves the current 3D viewport — probes, value labels and rendered scene — as a PNG.
#. Exit with ESC (or toggle Exit RT Mode in the pie menu).

RT Grid
-------

* Select a flat mesh and press L → Create Lumen RT Grid (or the Create RT Grid button in the RT box).
* The mesh is renamed Lumen_RT_Graph (RT_GRAPH) and a probe empty is created on every grid point. The Grid Spacing value (default 0.5 m) controls the probe density.
* Activate Lumen RT Mode afterwards — the whole grid now shows live values and statistics.

RT ISO mode
-----------

#. Press L → Lumen RT ISO Mode (or the N-panel toggle). The viewport runs the live contour shader over the rendered scene.
#. Configure in the N-panel RT box: Line Width, Line Alpha, Line Levels, Min / Max lux, Use Bands (filled contour bands instead of lines) and Colors (matplotlib colormap).
#. With Camera View Only the analysis is limited to the camera view frame; without it the whole viewport is covered.
#. Overwrite Scene Materials replaces materials with a neutral Lumen_overwrite material during the mode, so the ISO colors are easier to read — the original materials are restored on exit.
#. A color scale bar and min / max / mean stats are drawn on screen.
#. Save RT Screenshot (N-panel → RT box at the bottom, or the L-pie menu) captures the current viewport with the ISO overlay as a PNG via the file browser — handy for sharing contour results without a full render.

ISO from a render
-----------------

The Iso Lines from Render button (N-panel → Lumen Pro → Export) renders the beauty frames through the same contour shader offline and stores the result as the packed image Lumen_ISO_Overlay. The image can be used in the compositor to overlay the iso lines onto your render for the final output — see chapter 9.

A camera and a rendered render result are required: make sure the scene has a camera that frames your analysis, render the image first (image → any frame of the animation), and then run Iso Lines from Render. It reads the last render result present in Blender, so there is nothing to overlay without a rendered image.

Note: All realtime reading uses the lumen efficacy preference and honours Use Imperial (foot candles) if enabled. While a mode is active the analysis plane legend of the baked graphs is hidden to avoid cluttering the viewport.
