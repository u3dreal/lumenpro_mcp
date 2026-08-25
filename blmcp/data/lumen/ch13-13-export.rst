.. _ch13:

13. Export
==========

Lumen Pro provides three ways to get your analysis out of Blender: a formatted illuminance report, a contour overlay image from your final render, and raw per-pixel data as CSV. All of them work on a selected Lumen Graph object and live in the N-panel → Lumen Pro → Export box.

Report header
-------------

Before exporting, fill in the User, Client, Project and Installation fields at the top of the Export box. They appear in the report’s left sidebar (Client, Project, Installation, Date, Metric, User) — the date is filled in automatically and the Metric is always Illuminance (lux).

Lights for Export
-----------------

The Export box holds a Lights for Export list. Use the + button to add the selected light objects to the report, the − button to remove the selected row, and the × button to clear the whole list. Lights added here appear two ways in the report:

* as diamond markers on the graph — one per light, coloured per IES profile and numbered (1, 2, 3 …) in the order of the list;
* as a light profile line at the bottom of the page — a colour swatch plus the profile name, light count, and the representative light’s lumens (lm), candela (cd) and wattage (W).

If the list is empty, the report is exported without any light markers or the bottom light section.

Export Lumen Graph (A4 report)
------------------------------

#. Select the analysis plane that holds the illuminance data.
#. Click Export Lumen Graph. A file browser opens — pick the Format (PNG or PDF) and the destination file. Lumen Pro saves an A4 landscape report (matplotlib): the logo and report title in the header, the project sidebar (Client / Project / Installation / Date / Metric / User), the results block (Avg / Min / Max in lx, the Min/Avg and Min/Max uniformity ratios, and the % of the plane above 100 / 300 / 500 / 750 lx), and the colour plot of the plane — either the baked ISO-line image or freshly drawn contours following your ISO style, with a colorbar (no label — the Metric in the sidebar covers this) and metered axes (aspect equal). The report resolution follows the Mathplot Multiplier.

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
