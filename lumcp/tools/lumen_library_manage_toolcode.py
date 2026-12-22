# SPDX-FileCopyrightText: 2026 Gregor Quade (u3dreal)
#
# SPDX-License-Identifier: GPL-3.0-or-later

"""
Tool-code for managing the Lumen Pro IES library: folder, subdirs,
previews, profile listing and add/apply/convert actions.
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
    action: str = "list"  # list | set_folder | browse | refresh | select | add | apply | convert
    folder: str | None = None
    subdir: str | None = None
    search: str | None = None
    refresh: bool = False
    profile: str | None = None
    target_objects: list[str] | None = None
    color_temp: int = 4000
    use_area: bool = False
    location: list[float] | None = None


class Result(NamedTuple):
    status: str
    dir: str | None = None
    subdir: str | None = None
    subdirs: list[str] | None = None
    selected: str | None = None
    profiles: list[dict[str, object]] | None = None
    previews_ready: bool | None = None
    affected: list[str] | None = None
    message: str | None = None


_IES_EXTS = (".ies", ".IES", ".ldt", ".LDT")


def _scan_dir(base_dir: str) -> list[str]:
    import os  # pylint: disable=import-error,no-name-in-module

    if not base_dir or not os.path.isdir(base_dir):
        return []
    try:
        return sorted(
            fn for fn in os.listdir(base_dir) if fn.endswith(_IES_EXTS)
        )
    except OSError:
        return []


def _scan_subdirs(base_dir: str) -> list[str]:
    import os  # pylint: disable=import-error,no-name-in-module

    if not base_dir or not os.path.isdir(base_dir):
        return []
    out = []
    try:
        for fn in sorted(os.listdir(base_dir)):
            full = os.path.join(base_dir, fn)
            if os.path.isdir(full) and fn != "previews":
                out.append(fn)
    except OSError:
        pass
    return out


def _resolve_profile_filepath(wm, profile: str | None) -> str | None:
    import os  # pylint: disable=import-error,no-name-in-module

    lib_dir = wm.previews_dir
    if not lib_dir:
        return None
    sub = str(wm.subdirs)
    base = os.path.join(lib_dir, sub) if sub not in ("", "root") else lib_dir
    fname = profile or str(wm.previews)
    if not fname:
        return None
    return os.path.join(base, fname)


def _sync_ies_name(light) -> None:
    """Populate lumenpro metadata synchronously (the draw handler normally does it)."""
    import bpy  # pylint: disable=import-error,no-name-in-module

    try:
        import importlib  # pylint: disable=import-error,no-name-in-module
        read_ies = importlib.import_module(lumen_validate() + ".gizmo").read_ies
        read_ies(light)
        light.data.lumenpro.update = False
    except Exception:
        pass


def _add_from_file(filepath: str, color_temp: int, use_area: bool,
                   location: list[float] | None) -> str:
    import os  # pylint: disable=import-error,no-name-in-module
    import bpy  # pylint: disable=import-error,no-name-in-module
    import importlib  # pylint: disable=import-error,no-name-in-module
    add_ies_nodes = importlib.import_module(lumen_validate() + ".importer").add_ies_nodes

    cursor = bpy.context.scene.cursor
    original_cursor = tuple(cursor.location)
    if location is not None:
        cursor.location = __import__("mathutils").Vector(location)
    bpy.context.scene.use_area = use_area
    filename = os.path.split(filepath)[1]
    try:
        add_ies_nodes(filepath, map_kelvin_to_enum(color_temp), filename, False, use_area)
    finally:
        cursor.location = original_cursor
    light = bpy.context.active_object
    if light is None or light.type != "LIGHT":
        raise RuntimeError("IES import did not produce a light object")
    if location is not None:
        light.location = __import__("mathutils").Vector(location)
    _sync_ies_name(light)
    return light.name


def _convert_targets(filepath: str, color_temp: int, use_area: bool,
                     targets: list[str]) -> list[str]:
    import os  # pylint: disable=import-error,no-name-in-module
    import bpy  # pylint: disable=import-error,no-name-in-module
    import importlib  # pylint: disable=import-error,no-name-in-module
    add_ies_nodes = importlib.import_module(lumen_validate() + ".importer").add_ies_nodes

    resolved = [t for t in targets if t in bpy.data.objects]
    if not resolved:
        raise RuntimeError("convert: no valid target_objects")
    names: list[str] = []
    filename = os.path.split(filepath)[1]
    for tname in resolved:
        obj = bpy.data.objects[tname]
        if obj.type != "LIGHT":
            continue
        bpy.ops.object.select_all(action="DESELECT")
        obj.select_set(True)
        bpy.context.view_layer.objects.active = obj
        bpy.context.scene.use_area = use_area
        add_ies_nodes(filepath, map_kelvin_to_enum(color_temp), filename, True, use_area)
        light = bpy.context.active_object
        if light is not None:
            _sync_ies_name(light)
            names.append(light.name)
    return names


def _apply_targets(filepath: str, color_temp: int, use_area: bool,
                   targets: list[str]) -> list[str]:
    """Re-profile existing lumen light(s) in place, keeping placement and
    reusing the existing node setup (lightweight swap, like the N-panel Apply)."""
    import os  # pylint: disable=import-error,no-name-in-module
    import bpy  # pylint: disable=import-error,no-name-in-module
    import importlib  # pylint: disable=import-error,no-name-in-module
    ldt_to_ies = importlib.import_module(lumen_validate() + ".converter").ldt_to_ies

    resolved = [t for t in targets if t in bpy.data.objects]
    if not resolved:
        raise RuntimeError("apply: no valid target_objects (existing lumen lights)")

    filename = os.path.split(filepath)[1]
    is_ldt = filename.lower().endswith((".ldt", ".ldt"))
    names: list[str] = []
    for tname in resolved:
        obj = bpy.data.objects[tname]
        if obj.type != "LIGHT" or obj.get("lumen_type") != "LIGHT":
            continue
        # Load the IES/LDT text.
        if filename.lower().endswith((".ldt", ".ldt")):
            iestext, cct, _lumens = ldt_to_ies(filename, filepath)
        else:
            iestext = bpy.data.texts.load(os.path.realpath(bpy.path.abspath(filepath)))
            cct = color_temp

        nt = obj.data.node_tree
        if nt is None:
            continue
        # Reuse the existing IES texture node; drop the redundant extras.
        ies_node = None
        for n in nt.nodes:
            if n.bl_idname == "ShaderNodeTexIES":
                ies_node = n
                break
        if ies_node is not None:
            ies_node.mode = "INTERNAL"
            ies_node.ies = iestext
        # Reuse the first Blackbody node for the colour temperature.
        for n in nt.nodes:
            if n.bl_idname == "ShaderNodeBlackbody":
                try:
                    n.inputs[0].default_value = cct
                except Exception:
                    pass
                break
        # Keep the object name / data name aligned with the new profile.
        obj.name = filename
        obj.data.name = filename
        obj.data.lumenpro.update = True
        obj.data.lumenpro.ies_name = filename
        obj.data.energy = 1.0
        if use_area:
            obj.data.type = "AREA"
        else:
            obj.data.type = "POINT"
        _sync_ies_name(obj)
        names.append(obj.name)
    return names


def _invalidate_library_cache(wm) -> None:
    import importlib
    key = get_lumen_addon_key()
    lib = importlib.import_module(key + ".library") if key else None
    if lib is not None:
        pcoll = lib.preview_collections.get("lumen")
        if pcoll is not None:
            pcoll.previews_dir = ""
            pcoll.subdir = ""
            pcoll.previews = ()
    wm["subdirs"] = "0"


def _set_library_dir(wm, folder: str) -> None:
    import bpy  # pylint: disable=import-error,no-name-in-module
    import os  # pylint: disable=import-error,no-name-in-module

    real = os.path.realpath(bpy.path.abspath(folder))
    if not os.path.isdir(real):
        raise RuntimeError("Library folder does not exist: %s" % real)
    wm.previews_dir = real
    prefs = bpy.context.preferences.addons[lumen_validate()].preferences
    prefs.library_dir = real
    _invalidate_library_cache(wm)
    # Re-select root subdir for the new folder.
    wm.subdirs = "root"


def _set_library_subdir(wm, subdir: str | None) -> None:
    sub = "root" if subdir in ("", None) else subdir
    wm.subdirs = sub


def _select_profile(wm, profile: str) -> bool:
    try:
        wm.previews = profile
        return True
    except Exception:
        try:
            wm["previews"] = profile
            return True
        except Exception:
            return False


def _list_profiles(wm) -> tuple[list[str], list[dict[str, object]]]:
    import os  # pylint: disable=import-error,no-name-in-module
    import importlib  # pylint: disable=import-error,no-name-in-module
    lib = importlib.import_module(lumen_validate() + ".library")

    lib_dir = wm.previews_dir
    if not lib_dir:
        return [], []
    sub = str(wm.subdirs)
    base = os.path.join(lib_dir, sub) if sub not in ("", "root") else lib_dir
    files = _scan_dir(base)

    subdirs = []
    try:
        subdirs = [i[0] for i in lib.enum_subdirs_from_directory(wm, bpy.context)]
    except Exception:
        subdirs = _scan_subdirs(lib_dir)

    profiles: list[dict[str, object]] = []
    for fn in files:
        info: dict[str, object] = {"filename": fn}
        try:
            desc = lib.parse_ies_file(os.path.join(base, fn))
            info["description"] = desc
        except Exception:
            info["description"] = ""
        profiles.append(info)
    return subdirs, profiles


def main(params: Params) -> Result:
    import bpy  # pylint: disable=import-error,no-name-in-module

    lumen_validate()

    wm = bpy.context.window_manager
    action = params.action

    # --- Actions that set library state ------------------------------------
    if action == "set_folder":
        if not params.folder:
            return Result(status="error", message="set_folder requires folder")
        try:
            _set_library_dir(wm, params.folder)
        except RuntimeError as ex:
            return Result(status="error", message=str(ex))

    if params.subdir is not None and action in ("set_folder", "browse"):
        _set_library_subdir(wm, params.subdir)

    if action == "refresh":
        if not wm.previews_dir:
            return Result(status="error", message="No library folder set")
        wm.update = True  # triggers preview deletion + re-render on next enum draw
        _invalidate_library_cache(wm)

    if action == "select":
        if not params.profile:
            return Result(status="error", message="select requires profile (exact filename)")
        ok = _select_profile(wm, params.profile)
        if not ok:
            return Result(status="error", message="Failed to select profile %r" % params.profile)

    # --- Resolve library dir / profile for add|apply|convert ---------------
    affected: list[str] | None = None
    if action in ("add", "apply", "convert"):
        # Lumen Pro requires Cycles: the IES cage gizmo is only built when the
        # engine is Cycles (read_ies refuses otherwise). Switch the engine
        # automatically so the light is created correctly.
        if bpy.context.scene.render.engine != "CYCLES":
            bpy.context.scene.render.engine = "CYCLES"
        if not wm.previews_dir:
            return Result(status="error", message="No library folder set")
        filepath = _resolve_profile_filepath(wm, params.profile)
        if not filepath:
            return Result(status="error", message="No profile selected: provide profile or select one first")
        import os  # pylint: disable=import-error,no-name-in-module
        if not os.path.isfile(filepath):
            return Result(status="error", message="Profile file not found: %s" % filepath)
        # Keep the library grid selection in sync with the applied profile.
        if params.profile:
            _select_profile(wm, params.profile)
        try:
            if action == "add":
                affected = [_add_from_file(filepath, params.color_temp, params.use_area, params.location)]
            elif action == "apply":
                targets = params.target_objects or [bpy.context.active_object.name if bpy.context.active_object else None]
                targets = [t for t in targets if t]
                affected = _apply_targets(filepath, params.color_temp, params.use_area, targets)
            else:  # convert
                targets = params.target_objects or [bpy.context.active_object.name if bpy.context.active_object else None]
                targets = [t for t in targets if t]
                affected = _convert_targets(filepath, params.color_temp, params.use_area, targets)
        except RuntimeError as ex:
            return Result(status="error", message=str(ex))

    # --- Build result state ------------------------------------------------
    subdirs, profiles = _list_profiles(wm)
    selected = str(wm.previews) if str(wm.previews) else None
    if params.search:
        s = params.search.lower()
        profiles = [p for p in profiles if s in p["filename"].lower()]

    previews_ready = False
    if wm.previews_dir:
        import os  # pylint: disable=import-error,no-name-in-module
        previews_ready = os.path.isdir(os.path.join(wm.previews_dir, "previews"))

    return Result(
        status="ok",
        dir=wm.previews_dir or None,
        subdir=str(wm.subdirs),
        subdirs=subdirs or None,
        selected=selected,
        profiles=profiles or None,
        previews_ready=previews_ready,
        affected=affected,
    )
