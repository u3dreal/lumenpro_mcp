.. _ch5:

5. GLDF / L3D
=============

GLDF (Global Lighting Data Format) is an open XML/ZIP container for complete luminaires. It bundles the 3D geometry (L3D) with the photometric measurements, light-emitting objects / surfaces, and product information. Lumen Pro imports the file through File → Import → GLDF / L3D (*.gldf, *.l3d), or via the N-panel Import → GLDF / L3D. Cycles must be the active render engine.

Experimental: GLDF / L3D support is currently experimental. The format is not yet widely used by manufacturers and only a few public example files exist, so the importer has been tested against a limited set of files, so expect something to go wrong. Please report what you find so the support can be improved.
Importing a GLDF product
------------------------

#. Run File → Import → GLDF / L3D (or the N-panel import button) and pick a .gldf file.
#. A preview dialog opens with the product Name and Description read from product.xml.
#. Choose one of the available Variants (each variant groups a specific emitter + geometry combination of the product).
#. Click Import. Lumen Pro imports the L3D geometry with joints and positions, attaches an empty with lumen_type = 'GLDF' as the luminaire origin, imports the OBJ geometry with its materials and textures (units converted: cm/mm → m), and parents the photometric lights to the luminaire objects so the whole assembly moves as one.

If you pick a file whose data contains no product.xml or no valid variant, the import is cancelled and an error dialog is shown.

Joints
------

L3D files can define adjustable joints (e.g. for pendants and gimbal rings). Lumen Pro reconstructs the joint hierarchy: each joint is an empty at its declared position and rotation, sized to the part, and the child geometry is parented to it. Joint rotation limits from the L3D file become Limit Rotation constraints. Select the luminaire origin empty (a GLDF object) and open the GLDF tab in the 3D Viewport N-panel (GLDF Joints panel): it lists every joint and provides editable X / Y / Z rotation fields in degrees, each showing its allowed range (e.g. [-15.0° ... +15.0°]) so you can aim the light within its mechanical range.

Light-emitting objects & surfaces
---------------------------------

* Luminaire objects (LEO) and luminous surfaces (LES) from the L3D structure are represented in the scene, matching the real emitting parts of the fixture.
* The photometric data of the GLDF variant (“ldt” file) is applied to the emitted light as a Lumen Pro photometric light (IES/Polar grid) parented to the object. The Use Area Light toggle again selects a point or area emitting surface.

Tips
----

* The luminaire origin empty (visible as plain axes at the product mount point) is the convenient handle for placing and rotating the entire product.
* Photometric data and all Lumen Pro node groups behave exactly like the lights described in chapter 4 — edit lumens, temperature and inspect the data panel afterwards.
* Use the L-pie menu “Update Lumen Graph” after moving geometry if you already baked analysis for the imported scene.
