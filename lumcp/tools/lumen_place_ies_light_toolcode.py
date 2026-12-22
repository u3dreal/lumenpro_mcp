# SPDX-FileCopyrightText: 2026 Gregor Quade (u3dreal)
#
# SPDX-License-Identifier: GPL-3.0-or-later

"""
Tool-code for placing a photometric (IES/LDT) light at a world position,
with full Library + Import panel support.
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
    "read_graph_stats",
    "read_graph_pixels",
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
    source: str = "file"  # "file" | "library"
    filepath: str | None = None
    library_dir: str | None = None
    library_subdir: str | None = None
    library_file: str | None = None
    library_search: str | None = None
    action: str = "add"  # "add" | "apply"
    target_objects: list[str] | None = None
    location: list[float] | None = None
    rotation: list[float] | None = None
    color_temp: int = 4000
    use_area: bool = False
    light_name: str | None = None


class Result(NamedTuple):
    status: str
    name: str | None = None
    ies_name: str | None = None
    location: list[float] | None = None
    color_temp: int | None = None
    action: str | None = None
    library: dict[str, object] | None = None
    affected: list[str] | None = None
    message: str | None = None


_IES_EXTS = (".ies", ".IES", ".ldt", ".LDT")


def _library_files(lib_dir: str) -> list[str]:
    import os  # pylint: disable=import-error,no-name-in-module

    if not lib_dir or not os.path.isdir(lib_dir):
        return []
    try:
        return sorted(
            fn for fn in os.listdir(lib_dir) if fn.endswith(_IES_EXTS)
        )
    except OSError:
        return []


def _set_library_dir(wm, library_dir: str) -> None:
    import bpy  # pylint: disable=import-error,no-name-in-module
    import os  # pylint: disable=import-error,no-name-in-module

    real = os.path.realpath(bpy.path.abspath(library_dir))
    wm.previews_dir = real
    prefs = bpy.context.preferences.addons[get_lumen_addon_key()].preferences
    prefs.library_dir = real
    # Force the preview cache to rescan on next enum call.
    import importlib  # pylint: disable=import-error,no-name-in-module
    lib = importlib.import_module(lumen_validate() + ".library")
    pcoll = lib.preview_collections.get("lumen")
    if pcoll is not None:
        pcoll.previews_dir = ""
        pcoll.subdir = ""


def _set_library_subdir(wm, library_subdir: str) -> None:
    import bpy  # pylint: disable=import-error,no-name-in-module

    sub = "root" if library_subdir in ("", None) else library_subdir
    if sub == "root":
        wm["subdirs"] = "root"
    else:
        wm["subdirs"] = sub


def _select_library_file(wm, filename: str) -> None:
    # The previews enum is populated lazily; writing the item value selects it.
    try:
        wm.previews = filename
    except Exception:
        wm["previews"] = filename


def _resolve_library_path(wm) -> tuple[str, str, str] | None:
    """Return (dir, subdir, filepath) for the currently selected library entry."""
    import os  # pylint: disable=import-error,no-name-in-module

    d = wm.previews_dir
    if not d:
        return None
    fname = str(wm.previews)
    if not fname:
        return None
    sub = str(wm.subdirs)
    base = os.path.join(d, sub) if sub not in ("", "root") else d
    return (d, sub, os.path.join(base, fname))


def _sync_ies_name(light) -> None:
    """Populate lumenpro metadata synchronously (draw handler normally does it)."""
    import bpy  # pylint: disable=import-error,no-name-in-module

    try:
        import importlib  # pylint: disable=import-error,no-name-in-module
        read_ies = importlib.import_module(lumen_validate() + ".gizmo").read_ies
        read_ies(light)
        light.data.lumenpro.update = False
    except Exception:
        pass


def _apply_to_targets(params: Params, filepath: str) -> list[str]:
    """Reprofile target lumen lights in place (keep location/rotation)."""
    import bpy  # pylint: disable=import-error,no-name-in-module
    import os  # pylint: disable=import-error,no-name-in-module
    import importlib  # pylint: disable=import-error,no-name-in-module
    add_ies_nodes = importlib.import_module(lumen_validate() + ".importer").add_ies_nodes

    targets = params.target_objects or [bpy.context.active_object.name if bpy.context.active_object else None]
    targets = [t for t in targets if t and t in bpy.data.objects]
    if not targets:
        return []

    names = []
    col_enum = map_kelvin_to_enum(params.color_temp)
    filename = os.path.split(filepath)[1]
    for tname in targets:
        obj = bpy.data.objects[tname]
        if obj.type != "LIGHT":
            continue
        bpy.ops.object.select_all(action="DESELECT")
        obj.select_set(True)
        bpy.context.view_layer.objects.active = obj
        bpy.context.scene.use_area = params.use_area
        try:
            add_ies_nodes(filepath, col_enum, params.light_name or filename, True, params.use_area)
        except RuntimeError:
            continue
        # add_ies_nodes selects the object itself as active; keep its placement.
        light = bpy.context.active_object
        if params.rotation is not None and light is not None:
            light.rotation_euler = __import__("mathutils").Vector(params.rotation)
        if light is not None:
            _sync_ies_name(light)
            names.append(light.name)
    return names


def main(params: Params) -> Result:
    import bpy  # pylint: disable=import-error,no-name-in-module
    from mathutils import Vector  # pylint: disable=import-error,no-name-in-module

    lumen_validate()

    # Lumen Pro requires Cycles for IES imports (the cage gizmo needs it).
    # Switch the engine automatically so the light is created correctly.
    if bpy.context.scene.render.engine != "CYCLES":
        bpy.context.scene.render.engine = "CYCLES"

    wm = bpy.context.window_manager
    library: dict[str, object] = {}

    # --- 1. Update / report library state ---------------------------------
    if params.library_dir:
        _set_library_dir(wm, params.library_dir)
    if params.library_subdir is not None:
        _set_library_subdir(wm, params.library_subdir)

    lib_dir = wm.previews_dir or ""
    library["dir"] = lib_dir
    library["subdir"] = str(wm.subdirs)
    library["selected"] = str(wm.previews)

    if lib_dir:
        sub = str(wm.subdirs)
        scan_dir = __import__("os").path.join(lib_dir, sub) if sub not in ("", "root") else lib_dir
        library["files"] = _library_files(scan_dir)
        library["file_count"] = len(library["files"])

        import importlib  # pylint: disable=import-error,no-name-in-module
        lib = importlib.import_module(lumen_validate() + ".library")
        try:
            subdirs = lib.enum_subdirs_from_directory(wm, bpy.context)
            library["subdirs"] = [i[0] for i in subdirs]
        except Exception:
            library["subdirs"] = []

    # --- 2. Resolve the IES source ----------------------------------------
    resolved_filepath: str | None = None

    if params.source == "library":
        if not lib_dir:
            return Result(status="error", message="No library folder set: provide library_dir (or set one first)", library=library)

        sub = str(wm.subdirs)
        base = __import__("os").path.join(lib_dir, sub) if sub not in ("", "root") else lib_dir
        files = _library_files(base)
        library["files"] = files
        library["file_count"] = len(files)

        if params.library_file:
            if params.library_file in files:
                _select_library_file(wm, params.library_file)
                resolved_filepath = __import__("os").path.join(base, params.library_file)
            else:
                return Result(status="error", message=f"library_file {params.library_file!r} not in {sub or 'root'}: {files}", library=library)
        elif params.library_search:
            matches = [f for f in files if params.library_search.lower() in f.lower()]
            if len(matches) == 1:
                _select_library_file(wm, matches[0])
                resolved_filepath = __import__("os").path.join(base, matches[0])
            elif len(matches) > 1:
                library["search_matches"] = matches
                return Result(status="error", message=f"library_search {params.library_search!r} matched {len(matches)} files; use library_file or a more specific search", library=library)
            else:
                return Result(status="error", message=f"no library file matches {params.library_search!r}", library=library)
        else:
            # Use whatever is currently selected in the library.
            if str(wm.previews):
                resolved_filepath = __import__("os").path.join(base, str(wm.previews))
            else:
                return Result(status="error", message="No library file selected: provide library_file or library_search", library=library)
    else:
        if not params.filepath:
            return Result(status="error", message="source='file' requires filepath", library=library)
        resolved_filepath = params.filepath

    # --- 3. Perform action -------------------------------------------------
    affected: list[str] = []

    if params.action == "apply":
        affected = _apply_to_targets(params, resolved_filepath)
        if not affected:
            return Result(status="error", message="apply failed: provide target_objects (existing lumen lights)", library=library)
        return Result(
            status="ok",
            name=affected[0],
            ies_name=affected[0],
            action=params.action,
            location=params.location,
            color_temp=params.color_temp,
            library=library,
            affected=affected,
        )

    # action == "add": create a new light from file
    cursor = bpy.context.scene.cursor
    original_cursor = tuple(cursor.location)
    if params.location is not None:
        cursor.location = Vector(params.location)

    bpy.context.scene.use_area = params.use_area
    try:
        getattr(bpy.ops.lumenpro, "import")(
            filepath=resolved_filepath,
            color_temperature=map_kelvin_to_enum(params.color_temp),
            light_name=params.light_name or "IES",
        )
    except RuntimeError as ex:
        return Result(status="error", message=str(ex), library=library)
    finally:
        cursor.location = original_cursor

    light = bpy.context.active_object
    if light is None or light.type != "LIGHT":
        return Result(status="error", message="IES import did not produce a light object", library=library)

    if params.location is not None:
        light.location = Vector(params.location)
    if params.rotation is not None:
        light.rotation_euler = Vector(params.rotation)
    if params.light_name:
        light.name = params.light_name
        light.data.name = params.light_name

    _sync_ies_name(light)
    ies_name = light.data.lumenpro.ies_name

    return Result(
        status="ok",
        name=light.name,
        ies_name=ies_name,
        location=list(light.location),
        color_temp=params.color_temp,
        action=params.action,
        library=library,
        affected=[light.name],
    )
