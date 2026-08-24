.. _ch16:

16. Tips & Troubleshooting
==========================

“Select Cycles as Render Engine!”
---------------------------------

Every importer, converter and most analysis operators require Cycles. Switch in Render Properties → Render Engine before adding photometric lights, GLDF products or baking graphs.

Library shows “Choose a Folder”
-------------------------------

No Library Directory is set (or the folder is empty). Point the field in preferences, or set the folder picker in the Library box. After adding new IES files to the folder, use the refresh button to render the new previews.

License / activation issues
---------------------------

* Lumen Pro validates against the license server at Blender startup (and every 50th file load). Blender must reach lumenpro.eu — firewalls/proxies can block it. Without a valid, active response the add-on stays disabled.
* If a message box complains or the status stays empty, paste the key again (it is validated on Enter) and make sure the key is for the matching machine count.
* Before moving to a new computer, use Deactivate Lumen Pro (see chapter 2).

IES files failing to preview
----------------------------

Lumen Pro warns about unsupported details in the file metainformation, e.g. “TILT keyword not found, check your IES file”, “Units type should be either 1 (feet) or 2 (meters) using 2” or lamp-type messages (vertical / horizontal angle ranges). These are fall-backs — the light is still created with sensible defaults for the file type.

Analysis plane bakes “black” / all zeros
----------------------------------------

* Make sure the plane is inside the lit room (the gizmo and lights above it).
* Check that the lights emit (energy > 0) and the Include Sun / sky is present for daylighting.
* Increase Bake Samples if the result is noisy; enable denoising.
* After moving geometry, run Update Texture Grid (L-key → Update Lumen Graph) to re-bake.

Vertical TYPE180 profiles and area lights
-----------------------------------------

Lumen Pro warns that area lights are not suitable for vertical TYPE180 photometries and may alter the illumination. Use a point light (disable Use Area Light) for such profiles.

RT modes do not start
---------------------

RT modes require Rendered viewport shading. If the toggle seems to do nothing, switch shading to Rendered manually, then toggle the mode again. Probes are placed with Ctrl+Alt+left mouse button (release) over the surface.

Glazing panel is disabled
-------------------------

The Lumen Glazing panel needs an active material with Tvis / Rfvis / Rbvis float-curve nodes. Import the material from the Lumen assets first (see chapter 12).

General performance tips
------------------------

* Lower the graph cell size grid and bake samples during model exploration, raise it for the final results.
* For documentation-grade daylighting use CIE sky + EPW and an accumulated sky for annual values (see chapter 10).
* Use RT mode for probing while iterating — it is interactive and leaves the bakes untouched (see chapter 8).
* Baking hundreds of preview thumbnails can take a while — generate the library previews once on the fastest machine.

Support
-------

For further help, questions or to report a problem, visit lumenpro.eu or join the community on Discord. GLDF / L3D is experimental — samples from real manufacturers are always welcome to improve the importer. The format itself and its schema are open source on GitHub (globallightingdata/gldf, L3D in globallightingdata/l3d) — example luminaires can be found in the examples repository.

Lumen Pro 2 · User Manual · lumenpro.eu
