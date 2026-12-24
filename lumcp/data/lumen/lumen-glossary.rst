.. _lumen-glossary:

Lumen Pro Concept Glossary
==========================

Quick keyword map. Users of Lumen often describe things in everyday words;
the glossary bridges common search terms to Lumen's actual names and the
chapter where the feature lives.

Brightness, illuminance, lux
    Lux values live on a **Lumen Graph** (analysis plane). Chapter 7.

Analysis plane, measurement grid, texture grid
    Called a **Lumen Graph** (lightplane / light surface). Chapter 7.

Click to make a grid
    **Texture Grid from Faces** (click-to-graph) operator. Chapter 7.

Iso lines, iso contours, contour lines
    **RT ISO** (realtime iso) or matplotlib ISO overlay. Chapters 7-8.

Daylight, sky, sun, overcast, clear sky
    **CIE Sky** (standard sky models), EPW weather, Perez model. Chapter 10.

Weather file, climate data
    **EPW** weather files (energy-plus weather). Chapters 10-11.

Window glass, glass data, window optics
    **Glazing** (import from LBNL WINDOW). Chapter 12.

Place a light from a file
    **IES / LDT / GLDF** import. Chapters 4-6.

Legend, color scale, colour scale
    **Compositor legend** tool. Chapter 9.

Realtime probe, click to measure
    **RT Probe** and RT Grid modes. Chapter 8.

Uniformity
    min/avg and min/max ratios reported on a Lumen Graph. Chapter 7.

Report, print, PDF
    A4 matplotlib **export / report** generation. Chapter 13.

Photometric light, photometry, candela
    **Photometric Lights** (IES/LDT profiles). Chapter 4.

Product file, luminaire
    **GLDF / L3D** product import. Chapter 5.

Validation, accuracy, CIE 171
    **CIE 171:2006** validation test scenes. Chapter 15.

Maintenance factor, MF, depreciation
    **Maintenance factor** setting on photometric lights. Chapter 4.

Workplane height
    Standard analysis height (default 0.75 m above floor), used with Lumen Graph.

Lighting plan, lighting calculation, how many lights
    Preliminary **lumen method** layout: ``lumen_measure_room`` and ``lumen_plan_lighting``.
    See :ref:`lighting-planning`.

Utilization factor, UF, CU, coefficient of utilization
    Fraction of luminaire flux reaching the work plane; estimated or supplied in
    ``lumen_plan_lighting``. See :ref:`lighting-planning`.

Spacing ratio, S/H, spacing to mounting height, luminaire spacing
    Maximum spacing divided by mounting height above the work plane; controls
    expected uniformity. See :ref:`lighting-planning`.

Room index, room cavity ratio
    Room geometry measure ``L * W / (H_m * (L + W))`` used to estimate UF.
    See :ref:`lighting-planning`.
