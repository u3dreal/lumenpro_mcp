.. _ch14:

14. Preferences Reference
=========================

All add-on settings live in Edit → Preferences → Add-ons → Lumen Pro 2. They are split into sections; most appear only while the license is active.

License
-------

Lumen Pro LIC Key | Your license key (see chapter 2). Validation runs on entry.
Status / UUID | Server message + the machine UUID of this installation.
Deactivate Lumen Pro | Releases the key on this machine (shown while active).

IES diagram / gizmo
-------------------

Vertical Subdevision (50) | Vertical segments of the viewport polar gizmo mesh.
Horizontal Subdevisions (25) | Horizontal segments of the gizmo.
IES Mesh Color / IES Mesh Instance Color | Wireframe color of the photometric preview (selected and instanced).
Gizmo Scale (1.0) | Overall size of the polar gizmo.
Diagram Pixel (400) | Resolution of the on-screen photometric diagram.
Scale (1.0) / Position (0) | Size of the value legend overlay and its horizontal offset from the viewport centre (0 = centred, negative = left, positive = right).

Bake
----

Bake Samples (512) | Cycles samples per pixel used when baking a Lumen Graph.
Auto Texture Rendering (on) | After a bake, switches the viewport to Material shading automatically so the result is visible.

Library
-------

Library Directory | Global folder with your IES profiles — the IES library & previews are read from here.

Units / conversion
------------------

Use Imperial ( foot candela ) (off) | Shows all illuminance values as foot candles instead of lux.
Lumen Efficiency (177.83) | Luminous efficacy (lm/W) used to convert rendered radiance into lux everywhere.

Maintenance and glazing factors
-------------------------------

Maintenance Factor (0.9) | Ageing / soiling depreciation applied to every Lumen Pro light. Changing it updates the node inputs of all existing lights.
Glazing Transmission (0.74) | Simplified glazing transmission factor used by some analysis paths.

Scene settings reference: several analysis options are scene properties rather than add-on preferences — Graph Cell Size (0.3 m), graph Type / Colors / Style / Levels, Global Scale (min/max), and the matplotlib Colormap / Stops. They appear in the relevant N-panel sections and are described in their chapters.
