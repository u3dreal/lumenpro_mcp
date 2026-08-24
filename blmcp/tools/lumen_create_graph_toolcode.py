# SPDX-FileCopyrightText: 2026 Gregor Quade (u3dreal)
#
# SPDX-License-Identifier: GPL-3.0-or-later

"""
Tool-code for converting an existing mesh to a Lumen_Graph and baking it.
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
    object_name: str | None = None
    cell_size: float | None = None
    graph_mode: str | None = None


class Result(NamedTuple):
    status: str
    name: str | None = None
    graph_mode: str | None = None
    texture_size: list[int] | None = None
    stats: dict[str, object] | None = None
    message: str | None = None


def main(params: Params) -> Result:
    import bpy  # pylint: disable=import-error,no-name-in-module

    lumen_validate()

    obj = bpy.data.objects.get(params.object_name) if params.object_name else bpy.context.active_object
    if obj is None:
        return Result(status="error", message="No target object: provide object_name or select a mesh")
    if obj.type != "MESH":
        return Result(status="error", message="Target object {!r} is not a mesh".format(obj.name))
    if "lumen_type" in obj:
        return Result(status="error", message="Object {!r} is already a Lumen object".format(obj.name))

    if params.cell_size is not None and params.cell_size > 0:
        bpy.context.scene.cell_size = params.cell_size
    if params.graph_mode is not None:
        valid_modes = {"TEXTURE", "MATHPLOTLIB", "BARS", "VALUES"}
        if params.graph_mode not in valid_modes:
            return Result(status="error", message="Invalid graph_mode {!r}; expected one of {:s}".format(
                params.graph_mode, ", ".join(sorted(valid_modes))))
        bpy.context.scene.graph_mode = params.graph_mode

    bpy.ops.object.select_all(action="DESELECT")
    obj.select_set(True)
    bpy.context.view_layer.objects.active = obj

    try:
        bpy.ops.lumpro.create_lplane()
    except RuntimeError as ex:
        return Result(status="error", message=str(ex))

    graph = bpy.context.active_object
    if graph is None or graph.name != "Lumen_Graph" and "Lumen_Graph" not in graph.name:
        graph = bpy.data.objects.get("Lumen_Graph")

    if graph is None:
        return Result(status="error", message="Lumen graph creation did not produce an object")

    image = None
    try:
        image = graph.material_slots[0].material.node_tree.nodes["Image Texture"].image
    except (IndexError, AttributeError, KeyError):
        image = None

    return Result(
        status="ok",
        name=graph.name,
        graph_mode=bpy.context.scene.graph_mode,
        texture_size=[image.generated_width, image.generated_height] if image else None,
        stats=read_graph_stats(graph),
    )