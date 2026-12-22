.. _ch9:

9. Compositor tools
===================

Lumen Pro ships a set of premade compositing node groups and a legend generator. The node groups let you build flexible overlays — for example the same look as the realtime ISO lines (chapter 8) — but composited through the node editor: you can regenerate, recolor and recombine them live, on top of any render or viewport stream.

Enabling compositing (Blender 5.1 and newer)
--------------------------------------------

Lumen Pro supports Blender 5.1 and up, where the old “Use Nodes” toggle no longer exists. Compositing is driven by a compositing node group attached to the scene:

#. Open a Compositor editor (switch an editor type to Compositor).
#. In the Compositor header, click New to create a compositing node group. It becomes active for the current scene and is used by the render pipeline and by the realtime compositor.
#. Enable the Realtime Compositor in the 3D viewport header (the realtime-compositor dropdown → Realtime or Always) so the composite shows live in the viewport while you work — switch it off for full-performance viewport previews.
#. Make sure a Group Output node is present; if it is missing the compositor does not run.

Premade node-group assets
-------------------------

Lumen Pro registers its assets folder as the Lumen Pro asset library, which includes the pre-built compositor_nodes compositing node groups. Append a group from the asset browser (or from File → Append) inside your compositing group — several can be wired together:

* lumen compose — the base group: Render Layers → Exposure → Group Output. Use it as the backbone of your compositing setup.
* Analysis overlays — colorramp min max, Daylight Factor, DayLightFactor, area greater than and area less than recolor image regions by value, e.g. to highlight the iso-contour look from chapter 8.
* Line styles — line, single_line, three lines and dots draw contour-style line/hatch overlays over the image.
* Unit conversion — Units, W/m² to lux, W/m² to fc and rgb to W/m² convert between irradiance, illuminance and raw image values.
* Place Legend — places a legend image onto the frame (used together with the legend generator below).

The legend tool
---------------

The legend generator is one of the compositor tools: it creates a color legend image for your analysis and inserts it into the compositing node group, so an annotated scale is composited into the final frames. Its Lumen Pro Legend panel appears in the N-panel of the Compositor editor.

Legend items list
~~~~~~~~~~~~~~~~~

#. Click Add Legend Item to add steps. Each item has a value (a lux level), a color and a style (area bar or thin line). Use the + / − / up / down buttons to manage the list; values of new items step by 100 lx and cycle through rainbow hues as defaults.

Layout
~~~~~~

* Width (default 200) and Height (default 400) of the legend image.
* Margin (default 20) around the contents.
* Label (e.g. “Illuminance”) and Unit (e.g. “lx”) become the header Illuminance [lx] on top of the legend.
* Font Color and Background Color for the legend.
* Image Name — the Blender image that receives the legend (default Lumen_Legend).

Generating
~~~~~~~~~~

#. Click Generate Legend Image. Lumen Pro renders the legend offscreen (GPU), packs it into the named image and inserts an Image node with it into the compositing node group at a convenient position.
#. Connect the node’s Output into your setup (e.g. combined via Place Legend, a Mix, or an Overlay) so the legend lands where you want it in the frame — in Blender 5.1+ results flow to the Group Output node.
#. With the realtime compositor enabled, the legend appears live in the viewport; render to bake it into the frames.

Note: A legend corresponds to the ISO settings you choose for the contour overlays (chapter 8). For automated min/max legends from your analysis range use the on-plane scale bar of the Lumen Graph.
