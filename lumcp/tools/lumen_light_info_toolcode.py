# SPDX-FileCopyrightText: 2026 Gregor Quade (u3dreal)
#
# SPDX-License-Identifier: GPL-3.0-or-later

"""
Tool-code for inspecting a photometric (Lumen Pro) light object.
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
    name: str | None = None


class Result(NamedTuple):
    status: str
    name: str | None = None
    type: str | None = None
    lumen_type: str | None = None
    location: list[float] | None = None
    rotation: list[float] | None = None
    scale: list[float] | None = None
    light_type: str | None = None
    energy: float | None = None
    ies_name: str | None = None
    file_version: str | None = None
    total_lumens: float | None = None
    total_lumens_calc: float | None = None
    ui_lumens: float | None = None
    actual_lumens: float | None = None
    lumens_per_light: float | None = None
    lamps_num: int | None = None
    candela_multi: float | None = None
    candela_max: float | None = None
    v_angles_num: int | None = None
    h_angles_num: int | None = None
    photometric_type: int | None = None
    unit_type: int | None = None
    width: float | None = None
    length: float | None = None
    height: float | None = None
    temperature: float | None = None
    nodes: list[dict[str, object]] | None = None
    message: str | None = None


def main(params: Params) -> Result:
    import bpy  # pylint: disable=import-error,no-name-in-module

    lumen_validate()

    if params.name and params.name in bpy.data.objects:
        obj = bpy.data.objects[params.name]
    elif bpy.context.active_object is not None:
        obj = bpy.context.active_object
    else:
        return Result(status="error", message="No light specified and no active object")

    if obj.type != "LIGHT":
        return Result(status="error", name=obj.name, message="Object is not a light")

    lumen_type = obj.get("lumen_type")
    if lumen_type != "LIGHT":
        return Result(
            status="error",
            name=obj.name,
            message="Object is a light but not a Lumen photometric light (lumen_type != LIGHT). "
                    "Use lumen_place_ies_light / lumen_library_manage to convert it.",
        )

    light = obj.data
    p = light.lumenpro

    nodes: list[dict[str, object]] = []
    if light.node_tree is not None:
        for n in light.node_tree.nodes:
            node_info: dict[str, object] = {"name": n.name, "type": n.bl_idname}
            if n.bl_idname == "ShaderNodeTexIES":
                node_info["mode"] = n.mode
                try:
                    node_info["filepath"] = n.filepath
                except AttributeError:
                    pass
            elif n.bl_idname == "ShaderNodeBlackbody":
                try:
                    node_info["temperature"] = n.inputs[0].default_value
                except Exception:
                    pass
            nodes.append(node_info)

    temperature: float | None = None
    if light.node_tree is not None:
        for n in light.node_tree.nodes:
            if n.bl_idname == "ShaderNodeBlackbody":
                try:
                    temperature = float(n.inputs[0].default_value)
                except Exception:
                    pass
                break

    return Result(
        status="ok",
        name=obj.name,
        type=obj.type,
        lumen_type=str(lumen_type),
        location=list(obj.location),
        rotation=list(obj.rotation_euler),
        scale=list(obj.scale),
        light_type=light.type,
        energy=light.energy,
        ies_name=p.ies_name or None,
        file_version=p.file_version or None,
        total_lumens=p.total_lumens,
        total_lumens_calc=p.total_lumens_calc,
        ui_lumens=p.ui_lumens,
        actual_lumens=p.actual_lumens,
        lumens_per_light=p.lumens_per_light,
        lamps_num=p.lamps_num,
        candela_multi=p.candela_multi,
        candela_max=p.candela_max,
        v_angles_num=p.v_angles_num,
        h_angles_num=p.h_angles_num,
        photometric_type=p.photometric_type,
        unit_type=p.unit_type,
        width=p.width,
        length=p.length,
        height=p.height,
        temperature=temperature,
        nodes=nodes,
    )
