.. _ch13:

13. Export
==========

Lumen Pro provides three ways to get your analysis out of Blender: a formatted illuminance report, a contour overlay image from your final render, and raw per-pixel data as CSV. All of them work on a selected Lumen Graph object and live in the N-panel → Lumen Pro → Export box.

Report header
-------------

Before exporting, fill in the User, Client, Project and Installation fields at the top of the Export box — they are printed in the header line of the report together with the current date.

Export Lumen Graph (A4 report)
------------------------------

#. Select the analysis plane that holds the illuminance data.
#. Click Export Lumen Graph. A file browser opens — pick the Format (PNG or PDF) and the destination file. Lumen Pro saves an A4 portrait report (matplotlib): header (User / Client / Project / Installation / Date), the results block (min / max / mean in lx, plus the min/mean and min/max uniformity ratios), the logo, and the colour plot of the plane — either the baked ISO-line image or freshly drawn contours following your ISO style, with a “Illuminance [lx]” colorbar and metered axes (aspect equal). The report resolution follows the Mathplot Multiplier.

Iso Lines from Render
---------------------

#. Select the graph whose range your render represents and click Iso Lines from Render.
#. Lumen Pro renders the current frames through the contour shader (see RT ISO), stamps min / max / mean + a mini legend and writes the result into the packed image Lumen_ISO_Overlay in your blend file — ready to combine with the legend of chapter 9.

This requires a camera framing your analysis and a rendered render result present in Blender — render the image first, otherwise there is no beauty frame to draw the contours onto.

Export CSV
----------

Raw data export for further processing (e.g. in Excel / CAE tools):

#. Select the graph and click Export CSV.
#. Choose a destination file. For every pixel of the analysis plane the CSV writes one row with: X / Y / Z world coordinates (m), the pixel area (m²), the visible irradiance (W/m²) and the illuminance (lux).

Tip: Reports honour the Use Imperial preference — the A4 plot’s colorbar and values switch to foot candles when enabled.
