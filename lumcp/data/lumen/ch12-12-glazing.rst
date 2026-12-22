.. _ch12:

12. Glazing
===========

Lumen Pro imports angle-dependent window optics from LBNL’s WINDOW program reports (the de-facto tool for window performance data) into a material, so your daylighting analysis uses the real transmittance / reflectance of the glazing at every incidence angle.

Preparation
-----------

* Open the Asset Browser and drag the Lumen Glazing material onto the glazing object. This creates a material whose node tree already contains the required Tvis (visible transmittance), Rfvis (front reflectance) and Rbvis (back reflectance) Float Curve nodes, plus the optional transmittance and reflectance RGB nodes that receive the integrated colors.
* Select the glazing material so it is active (the tool writes into context.material).

Applying glazing data
---------------------

#. Open the Shader Editor and switch the sidebar (N-panel) to the Node category — the Lumen Glazing panel appears (it shows only for shader/material editing).
#. Either pick a glazing from the bundled assets folder (dropdown “Glazing File”) and click Apply, or load your own report with Import from File (*.txt).
#. Lumen Pro parses the WINDOW report (Optical Properties for Glazing System): the incidence-angle table with per-angle Tvis, Rfvis and Rbvis values (the trailing hemispherical average is skipped), and optionally the CIELAB color properties, which are converted to linear RGB and fed into the color nodes.
#. The float curves are repopulated with the measured pairs and the material is refreshed. From now on the glass reacts correctly to oblique light, exactly like the measured pane.

Note: The curves and color nodes must already exist in the material’s node tree — if they are missing, the panel disables itself with “Material lacks required curves”. Apply the Lumen Glazing material from the Asset Browser first.
