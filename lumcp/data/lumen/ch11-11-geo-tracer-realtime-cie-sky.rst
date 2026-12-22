.. _ch11:

11. Geo Tracer (Realtime CIE Sky)
=================================

Geo Tracer is Lumen Pro’s Geometry-Nodes based tracer for realtime daylight analysis. Instead of baking a static environment image, it evaluates the CIE sky and weather data directly inside Blender’s node graph — so moving the sun, changing the date or the sky model updates the illumination live in the viewport.

It ships as custom geometry node groups (Lumen Sun Sky, Lumen Accumulative Sky) that you add to your analysis mesh from the asset library. The whole sky / weather model lives in the node tree and can be combined freely with other geometry nodes.

Geo Tracer panel
----------------

The N-panel → Lumen Pro tab → Geo Tracer box provides weather data tools for the node groups:

* Download Weather Files — opens the EPW weather map (ladybug.tools / EPWmap) in your browser so you can fetch real climate files for your location.
* Import Weather Data (EPW/WEA) — loads an .epw or Radiance .wea file. The operator writes two CSV files next to your weather file (weather_data.csv with month, day, hour, dni, dhi rows, and weather_meta.csv with lat, lon, tz, elevation) and wires them into the CSV sockets of the node group on your active Lumen mesh — the tracer can then drive the sun position and irradiances from the real hourly data.

Workflow
--------

#. Create or select the analysis mesh you want to shade with the tracer.
#. Add a Lumen Sun Sky node group (from the Lumen asset library) as a Geometry Nodes modifier. The operator requires a Lumen object with a node-group modifier to import weather data.
#. (Optional) Import your EPW / WEA weather file from the Geo Tracer panel — it fills the node’s weather_csv / meta_csv sockets with the generated CSVs.
#. Drive the node inputs for date, time and sky type. The viewport reflects the daylight conditions in realtime.

Node groups
-----------

All Geo Tracer node groups are part of the Lumen Pro asset library (geo_nodes) and are evaluated by Blender normally. The two main tracers:

* Lumen Sun Sky — the realtime tracer. Inputs: name, weather_csv / meta_csv, the month / day / hour start+end range, and the display toggles Compass, Analemma, Sun Vectors and Limits.
* Lumen Accumulative Sky — aggregates many sky states into one result. Adds the Subdivision Type and Sky Components menus and the Accumulate in Sensor toggle; it sums hourly contributions over the selected date/hour range (for annual / seasonal averages on a sensor grid).
* Lumen CIE Sky — a single, static sky state from Day Of Year, Sun Altitude / Sun Azimuth, DNI / DHI and Dew Point — useful when you do not need weather data.

Supporting groups round out the tracer: Lumen Compass, Lumen Date, Lumen Location, Lumen Day Of Year, the sensor grid (Lumen Sensor, Lumen Sensor Grid / Grid Loop), Lumen Statistics, Lumen Filter EPW Data / Lumen Sample EPW, Lumen Display Values, Lumen Legend, Lumen Texture to Grid and the solar-astronomy / CIE helpers (Sun Vector, altitude / azimuth, decl, eot, ha, lst, tc, the CIE type0 / linear coefficient formula groups and DLA EN DIN 17037 for glare/daylight-assessment shading) — all reusable inside your own geometry-node trees.

Note: The tracer’s node groups are part of the Lumen Pro assets and are evaluated by Blender normally — they are compatible with all other Geometry Nodes and can be combined with the analysis plane workflows described in chapter 7. In development: The Geo Tracer and its node groups are under active development. Some parameters and combinations are not fully documented yet and the node interfaces may change between releases. Please report anything that does not behave as expected on Discord.
