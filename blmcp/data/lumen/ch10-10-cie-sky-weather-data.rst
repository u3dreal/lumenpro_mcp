.. _ch10:

10. CIE Sky & Weather Data
==========================

Lumen Pro generates physically based CIE standard skies and combines them with real EPW climate data for daylighting analysis. The sky is baked into an equirectangular High-Dynamic-Range environment image and plugged into the World background of your scene.

Setting up the sky
------------------

#. Open the N-panel → Lumen Pro tab → CIE Sky box.
#. Click Setup CIE Sky Environment. Lumen Pro builds the world shader (Lumen_CIE_Sky_Env environment texture → Background → World Output) and generates the initial sky image.
#. Pick a Sky Type — from the CIE standard series (overcast 1–5, partly cloudy 6–11, clear skies 12–16) plus the Perez all-weather model (default).
#. Set the daylight via Sun Altitude, Sun Azimuth, DHI (diffuse horizontal irradiance) and DNI (direct normal irradiance). If Include Sun is on, a bright solar disc is baked directly into the texture — there is no separate sun light object, which keeps the analysis clean.
#. Ground Reflection controls the ground luminance (DHI/π · reflection).
#. Choose a Resolution (Low 256×128 up to Ultra 2048×1024, or Custom) and click Update Sky Texture. Enable Auto Update to regenerate automatically whenever a parameter changes.

EPW weather data
----------------

EPW files (EnergyPlus / Ladybug) provide per-hour climate data for any location:

#. Click Load EPW Data and choose a .epw file. Lumen Pro reads the location (latitude / longitude / timezone from the header) and the hourly GHI / DNI / DHI (plus their illuminance equivalents and zenith luminance).
#. The Ev,d,med value (the median daylight illuminance of the brightest half of the year) is computed automatically — this is the reference value used for daylight-factor-based assessments.
#. The EPW fields now drive the Month / Day / Hour (and day-of-year) sliders: choosing a date & time sets the sun position and irradiances from the weather file, so the sky matches the real sun ” for that moment.

Accumulated sky
---------------

With EPW data loaded you can aggregate many sky states into one average sky:

#. Enable Calculate Accumulated Sky in the Accumulated Sky box.
#. Set the start / end date (month, day, hour) and the Time Step in hours (minimum 1 minute).
#. Click Calculate Accumulated Sky. Lumen Pro walks the EPW data through the range, computes a CIE sky for each step and sums them into one image (Lumen_Accumulated_Sky) that is plugged into the world — your annual average daylight situation as a single environment.

The calculation runs in the background: Blender stays fully responsive while a progress bar in the viewport shows the percentage and step count. Press ESC to cancel at any point. The Chunk Size (steps processed per frame, adjustable in the F6 redo popup before starting) trades calculation speed against UI responsiveness — larger chunks finish faster but make Blender less responsive.

Import CIE Sky (CSV)
--------------------

The Import CIE Sky button loads a per-patch sky CSV (Tregenza-style subdivision with direct beam / diffuse horizontal data) and rasterizes it into the same equirectangular environment, useful for external sky-model / simulation tools.

Geo Tracer & realtime CIE skies
-------------------------------

For realtime sky analysis in the viewport, Lumen Pro provides the Geo Tracer workflow: a Geometry Nodes based tracer that evaluates the CIE sky (and EPW weather) inside Blender’s node graph. See the next chapter.
