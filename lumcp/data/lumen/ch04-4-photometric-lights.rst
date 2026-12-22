.. _ch4:

4. Photometric Lights
=====================

A photometric light is a Cycles light that emits exactly according to a real luminaire’s candela distribution, defined in an IES or LDT photometric file. Lumen Pro reads the file and builds a node setup with an IES texture, a blackbody temperature and its luminaire group (Lumen_point or Lumen_area).

Creating a new photometric light
--------------------------------

#. Make sure Cycles is the active render engine (Lumen Pro refuses to import otherwise).
#. Add the light: Shift+A → Light → Photometric, or open the N-panel (Lumen Pro tab) and click Import → IES / LDT.
#. Pick your file (as well as listing .ies and .ldt, the loader also accepts the uppercase .LDT extension common on Windows).
#. Choose a Color Temperature (1700–20000K) and, if you like, a Name. LDT files are converted to IES internally.
#. Confirm. A point light is created at the 3D cursor with the full Lumen node tree wired up.

The toggle Use Area Light in the Lumen Pro N-panel (Library section) switches the import to an area light instead of a point light.

Converting an existing light
----------------------------

You can also turn an existing Blender light into a photometric one:

#. Select the light object(s) you want to convert.
#. Run Import → IES / LDT in the N-panel and pick the photometric file (or use Convert from the library).
#. Confirm the color temperature. The light keeps its location and scene placement, while its data and node setup are replaced by the IES-based network.

The light data panel
--------------------

Select a photometric light and switch to Light properties (lightbulb icon). The Lumen Pro panel shows:

* Lumen — editable total luminous flux in lm with a reset button (returns to the file’s value).
* Temperature — the blackbody temperature in Kelvin (also editable in the node editor).
* A live preview of the photometric profile, plus a summary table with all file data — name, IESNA format version, photometric type, number of lamps, total / per-lamp lumens, watts, lm/W, efficiency, maximum candela, dimensions, LEO shape, ballast factor, lamp mounting type and the vertical / horizontal angle counts.

Maintenance factor
------------------

Every Lumen light applies the Maintenance Factor preference (default 0.9) through its node group. Changing the preference updates all existing Lumen lights automatically.

Note: Lumen photometric lights expose their data through the lumen_type property. A full description of the IES profile file is available in the node setup; the polar diagram gizmo is covered in chapter 7 and chapter 8.
