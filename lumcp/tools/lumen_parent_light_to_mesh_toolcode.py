# SPDX-FileCopyrightText: 2026 Gregor Quade (u3dreal)
#
# SPDX-License-Identifier: GPL-3.0-or-later

"""
Tool-code for parenting a photometric light to a mesh and instancing it on
mesh vertices as a wire mesh.
"""

__all__ = (
    "Params",
    "Result",
    "main",
)

from typing import NamedTuple

# @include_begin: _lumen_helpers.py

# SPDX-FileCopyrightText: 2026 Gregor Quade (u3dreal)
#
# SPDX-License-Identifier: GPL-3.0-or-later

"""
Shared helpers for Lumen Pro tool-code modules.

This file is intended to be included via ``# @include_begin: _lumen_helpers.py``
in ``*_toolcode.py`` modules.
"""

__all__ = (
    "get_lumen_addon_key",
    "lumen_validate",
    "lumen_module",
    "lumen_attr",
    "read_graph_pixels",
    "read_graph_stats",
    "map_kelvin_to_enum",
)

from typing import Any

# Placeholder types for Blender Python objects (no stubs available).
_Object = Any


def get_lumen_addon_key() -> str | None:
    import bpy  # pylint: disable=import-error,no-name-in-module

    for key in bpy.context.preferences.addons.keys():
        if "lumen" in key.lower():
            return key
    return None


def lumen_validate() -> str:
    key = get_lumen_addon_key()
    if key is None:
        raise RuntimeError(
            "Lumen Pro is not installed or enabled in this Blender session. "
            "Install Lumen Pro from https://lumenpro.eu/ and enable it in Preferences > Add-ons."
        )
    return key


def lumen_module(name: str) -> Any:
    """Import a Lumen Pro submodule using the resolved addon key."""
    import importlib  # pylint: disable=import-error,no-name-in-module
    key = lumen_validate()
    return importlib.import_module(key + "." + name)


def lumen_attr(name: str, attr: str) -> Any:
    """Return an attribute of a Lumen Pro submodule."""
    mod = lumen_module(name)
    return getattr(mod, attr)


def read_graph_pixels(obj: _Object, prefs: Any) -> tuple[float, float, float, float, float, float, float, float, float, float]:
    """Read baked image pixels from a Lumen_Graph and return lux stats.

    Returns (min, max, mean, min_mean, min_max, pct_100, pct_300, pct_500, pct_750, pixel_count).
    """
    import numpy as np  # pylint: disable=import-error,no-name-in-module

    if obj.get("min_lux") is not None:
        return (
            obj["min_lux"], obj["max_lux"], obj["mean_lux"],
            obj["mmean_lux"], obj["mmax_lux"],
            obj["percent_lux_100"], obj["percent_lux_300"],
            obj["percent_lux_500"], obj["percent_lux_750"],
            0,  # pixel count not stored, skip
        )

    # Fallback: read from image pixels
    try:
        texture = obj.material_slots[0].material.node_tree.nodes["Image Texture"]
        image = texture.image
    except (IndexError, AttributeError, KeyError):
        return (0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0)

    width = image.generated_width
    height = image.generated_height
    if width == 0 or height == 0:
        return (0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0)

    pixels = np.array(image.pixels, dtype=np.float32)
    pixels = pixels.reshape(height, width, 4)
    alpha = pixels[..., 3]
    valid = alpha > 0.0
    coefficients = np.array([0.2126, 0.7152, 0.0722], dtype=np.float32)
    luminance = np.dot(pixels[..., :3], coefficients)
    luminance *= prefs.lumen_efficacy * np.pi
    luminance = luminance[valid]

    if luminance.size == 0:
        return (0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0)

    mn = float(np.min(luminance))
    mx = float(np.max(luminance))
    mu = float(np.mean(luminance))
    mmean = mn / mu if mu != 0 else 0.0
    mmax = mn / mx if mx != 0 else 0.0
    p100 = float(np.mean(luminance > 100) * 100)
    p300 = float(np.mean(luminance > 300) * 100)
    p500 = float(np.mean(luminance > 500) * 100)
    p750 = float(np.mean(luminance > 750) * 100)

    return (mn, mx, mu, mmean, mmax, p100, p300, p500, p750, luminance.size)


def read_graph_stats(obj: _Object) -> dict[str, object]:
    """Return a dict of lux stats for a Lumen_Graph, or None if not baked."""
    if obj.get("min_lux") is not None:
        return {
            "min_lux": obj["min_lux"],
            "max_lux": obj["max_lux"],
            "mean_lux": obj["mean_lux"],
            "mmean_lux": obj["mmean_lux"],
            "mmax_lux": obj["mmax_lux"],
            "percent_lux_100": obj["percent_lux_100"],
            "percent_lux_300": obj["percent_lux_300"],
            "percent_lux_500": obj["percent_lux_500"],
            "percent_lux_750": obj["percent_lux_750"],
        }
    return None


_MAP_KELVIN = [
    (1700, "T1700"), (1850, "T1850"), (2700, "T2700"),
    (3000, "T3000"), (3200, "T3200"), (3500, "T3500"),
    (4000, "T4000"), (4100, "T4100"), (5000, "T5000"),
    (5600, "T5600"), (6000, "T6000"), (6500, "T6500"),
    (7000, "T7000"), (8000, "T8000"), (9000, "T9000"),
    (20000, "T20000"),
]


def map_kelvin_to_enum(kelvin: int) -> str:
    """Map a Kelvin colour temperature to the nearest Lumen ``Txxxx`` enum string."""
    best = min(_MAP_KELVIN, key=lambda pair: abs(pair[0] - kelvin))
    return best[1]

# @include_end


class Params(NamedTuple):
    mesh_object: str | None = None
    light_object: str | None = None
    library_dir: str | None = None
    library_subdir: str | None = None
    library_file: str | None = None
    library_search: str | None = None
    use_area: bool = False


class Result(NamedTuple):
    status: str
    mesh: str | None = None
    light: str | None = None
    source: str | None = None
    vertex_count: int | None = None
    faces_removed: int | None = None
    instance_type: str | None = None
    library: dict[str, object] | None = None
    message: str | None = None


_IES_EXTS = (".ies", ".IES", ".ldt", ".LDT")


def _library_files(lib_dir: str) -> list[str]:
    import os  # pylint: disable=import-error,no-name-in-module

    if not lib_dir or not os.path.isdir(lib_dir):
        return []
    try:
        return sorted(fn for fn in os.listdir(lib_dir) if fn.endswith(_IES_EXTS))
    except OSError:
        return []


def _set_library_dir(wm, library_dir: str) -> None:
    import bpy  # pylint: disable=import-error,no-name-in-module
    import importlib  # pylint: disable=import-error,no-name-in-module
    import os  # pylint: disable=import-error,no-name-in-module

    real = os.path.realpath(bpy.path.abspath(library_dir))
    wm.previews_dir = real
    prefs = bpy.context.preferences.addons[get_lumen_addon_key()].preferences
    prefs.library_dir = real
    lib = importlib.import_module(lumen_validate() + ".library")
    pcoll = lib.preview_collections.get("lumen")
    if pcoll is not None:
        pcoll.previews_dir = ""
        pcoll.subdir = ""


def _set_library_subdir(wm, library_subdir: str) -> None:
    sub = "root" if library_subdir in ("", None) else library_subdir
    if sub == "root":
        wm["subdirs"] = "root"
    else:
        wm["subdirs"] = sub


def _select_library_file(wm, filename: str) -> None:
    try:
        wm.previews = filename
    except Exception:
        wm["previews"] = filename


def main(params: Params) -> Result:
    import bpy  # pylint: disable=import-error,no-name-in-module
    import os  # pylint: disable=import-error,no-name-in-module

    lumen_validate()
    scene = bpy.context.scene
    wm = bpy.context.window_manager

    # --- Resolve mesh -----------------------------------------------------
    mesh = bpy.data.objects.get(params.mesh_object) if params.mesh_object else None
    if mesh is None:
        meshes = [o for o in bpy.context.selected_objects if o.type == "MESH"]
        if len(meshes) == 1:
            mesh = meshes[0]
        else:
            active = bpy.context.view_layer.objects.active
            if active is not None and active.type == "MESH":
                mesh = active
    if mesh is None or mesh.type != "MESH":
        return Result(status="error", message="Select exactly one mesh or provide mesh_object")
    if "lumen_type" in mesh and mesh["lumen_type"] == "GRAPH":
        return Result(status="error", message="Lumen graph cannot be used as instancing mesh")

    # --- Resolve selected light ------------------------------------------
    light = bpy.data.objects.get(params.light_object) if params.light_object else None
    if light is not None and light.type != "LIGHT":
        return Result(status="error", message="light_object {!r} is not a light".format(params.light_object))
    if light is None and not params.light_object:
        lights = [o for o in bpy.context.selected_objects if o.type == "LIGHT"]
        if len(lights) > 1:
            return Result(status="error", message="Select at most one light")
        if len(lights) == 1:
            light = lights[0]

    source = "selected" if light is not None else "library"
    library: dict[str, object] = {}
    library_ready = False

    if light is None:
        if params.library_dir:
            _set_library_dir(wm, params.library_dir)
        if params.library_subdir is not None:
            _set_library_subdir(wm, params.library_subdir)

        lib_dir = wm.previews_dir or ""
        sub = str(wm.subdirs)
        base = os.path.join(lib_dir, sub) if sub not in ("", "root") else lib_dir
        files = _library_files(base)
        library = {
            "dir": lib_dir,
            "subdir": sub,
            "selected": str(wm.previews),
            "files": files,
            "file_count": len(files),
        }
        if not lib_dir:
            return Result(status="error", message="No library folder set: provide library_dir or select a light", library=library)

        if params.library_file:
            if params.library_file not in files:
                return Result(status="error", message="library_file {!r} not in library".format(params.library_file), library=library)
            _select_library_file(wm, params.library_file)
            library["selected"] = params.library_file
            library_ready = True
        elif params.library_search:
            matches = [f for f in files if params.library_search.lower() in f.lower()]
            if len(matches) == 1:
                _select_library_file(wm, matches[0])
                library["selected"] = matches[0]
                library_ready = True
            elif len(matches) > 1:
                library["search_matches"] = matches
                return Result(status="error", message="library_search {!r} matched {} files; use library_file or a more specific search".format(params.library_search, len(matches)), library=library)
            else:
                return Result(status="error", message="no library file matches {!r}".format(params.library_search), library=library)
        elif str(wm.previews):
            library_ready = True

        if not library_ready:
            return Result(status="error", message="No library file selected: provide library_file or library_search", library=library)

        if scene.render.engine != "CYCLES":
            scene.render.engine = "CYCLES"
        scene.use_area = params.use_area

    # --- Select and run addon operator -----------------------------------
    faces_before = len(mesh.data.polygons)
    bpy.ops.object.select_all(action="DESELECT")
    mesh.select_set(True)
    bpy.context.view_layer.objects.active = mesh
    if light is not None:
        light.select_set(True)
        bpy.context.view_layer.objects.active = light

    try:
        res = bpy.ops.lumpro.parent_light_to_mesh()
    except RuntimeError as ex:
        return Result(status="error", message=str(ex), library=library if library else None)
    if "FINISHED" not in res:
        return Result(status="error", message="parent_light_to_mesh did not finish", library=library if library else None)

    active = bpy.context.view_layer.objects.active
    if active is not None and active.type == "LIGHT":
        light = active
    if light is None:
        return Result(status="error", message="parent_light_to_mesh produced no light")

    faces_removed = max(0, faces_before - len(mesh.data.polygons))
    return Result(
        status="ok",
        mesh=mesh.name,
        light=light.name,
        source=source,
        vertex_count=len(mesh.data.vertices),
        faces_removed=faces_removed,
        instance_type=mesh.instance_type,
        library=library if library else None,
    )
