# SPDX-FileCopyrightText: 2026 Gregor Quade (u3dreal)
#
# SPDX-License-Identifier: GPL-3.0-or-later

"""
Tool-code for reading / changing the Lumen Pro graph settings
(N-panel "Texture Grids" box).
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
    graph_mode: str | None = None
    cell_size: float | None = None
    iso_color: str | None = None
    iso_style: str | None = None
    iso_line_width: float | None = None
    iso_levels: int | None = None
    iso_font_size: int | None = None
    iso_grid_size: int | None = None
    mathplot_multiplier: int | None = None
    use_global_scale: bool | None = None
    global_scale_min: float | None = None
    global_scale_max: float | None = None
    use_pass_direct: bool | None = None
    use_pass_indirect: bool | None = None
    diffuse_bounces: int | None = None
    bake_samples: int | None = None
    use_denoising: bool | None = None
    matplotlib_colormap: str | None = None
    colormap_num_stops: int | None = None


class Result(NamedTuple):
    status: str
    settings: dict[str, object] | None = None
    message: str | None = None


_VALID_GRAPH_MODES = {"TEXTURE", "MATHPLOTLIB", "BARS", "VALUES"}
_VALID_ISO_STYLES = {"BLACK_LINES", "COLORED_LINES", "FILLED_CONTOUR", "GRID_NUMBERS"}


def main(params: Params) -> Result:
    import bpy  # pylint: disable=import-error,no-name-in-module

    lumen_validate()
    prefs = bpy.context.preferences.addons[lumen_validate()].preferences
    scene = bpy.context.scene

    # Validate enums up-front.
    if params.graph_mode is not None and params.graph_mode not in _VALID_GRAPH_MODES:
        return Result(status="error", message="Invalid graph_mode {!r}; expected one of {:s}".format(
            params.graph_mode, ", ".join(sorted(_VALID_GRAPH_MODES))))
    if params.iso_style is not None and params.iso_style not in _VALID_ISO_STYLES:
        return Result(status="error", message="Invalid iso_style {!r}; expected one of {:s}".format(
            params.iso_style, ", ".join(sorted(_VALID_ISO_STYLES))))

    # --- Apply requested changes -------------------------------------------
    if params.graph_mode is not None:
        scene.graph_mode = params.graph_mode
    if params.cell_size is not None and params.cell_size > 0:
        scene.cell_size = params.cell_size
    if params.iso_color is not None:
        scene.iso_color = params.iso_color
    if params.iso_style is not None:
        scene.iso_style = params.iso_style
    if params.iso_line_width is not None:
        scene.iso_line_width = params.iso_line_width
    if params.iso_levels is not None:
        scene.iso_levels = params.iso_levels
    if params.iso_font_size is not None:
        scene.iso_font_size = params.iso_font_size
    if params.iso_grid_size is not None:
        scene.iso_grid_size = params.iso_grid_size
    if params.mathplot_multiplier is not None:
        scene.matplotlib_resize_factor = params.mathplot_multiplier
    if params.use_global_scale is not None:
        scene.use_global_scale = params.use_global_scale
    if params.global_scale_min is not None:
        scene.global_scale_min = params.global_scale_min
    if params.global_scale_max is not None:
        scene.global_scale_max = params.global_scale_max
    if params.use_pass_direct is not None:
        scene.render.bake.use_pass_direct = params.use_pass_direct
    if params.use_pass_indirect is not None:
        scene.render.bake.use_pass_indirect = params.use_pass_indirect
    if params.diffuse_bounces is not None:
        scene.cycles.diffuse_bounces = params.diffuse_bounces
    if params.bake_samples is not None and params.bake_samples > 0:
        prefs.bake_samples = params.bake_samples
    if params.use_denoising is not None:
        scene.cycles.use_denoising = params.use_denoising
    if params.matplotlib_colormap is not None:
        scene.selected_matplotlib_colormap = params.matplotlib_colormap
    if params.colormap_num_stops is not None:
        scene.matplotlib_colormap_num_stops = params.colormap_num_stops

    settings: dict[str, object] = {
        "graph_mode": scene.graph_mode,
        "cell_size": scene.cell_size,
        "iso_color": scene.iso_color,
        "iso_style": scene.iso_style,
        "iso_line_width": scene.iso_line_width,
        "iso_levels": scene.iso_levels,
        "iso_font_size": scene.iso_font_size,
        "iso_grid_size": scene.iso_grid_size,
        "mathplot_multiplier": scene.matplotlib_resize_factor,
        "use_global_scale": scene.use_global_scale,
        "global_scale_min": scene.global_scale_min,
        "global_scale_max": scene.global_scale_max,
        "use_pass_direct": scene.render.bake.use_pass_direct,
        "use_pass_indirect": scene.render.bake.use_pass_indirect,
        "diffuse_bounces": scene.cycles.diffuse_bounces,
        "bake_samples": prefs.bake_samples,
        "use_denoising": scene.cycles.use_denoising,
        "matplotlib_colormap": scene.selected_matplotlib_colormap,
        "colormap_num_stops": scene.matplotlib_colormap_num_stops,
    }

    return Result(status="ok", settings=settings)
