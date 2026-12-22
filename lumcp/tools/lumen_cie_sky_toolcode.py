# SPDX-FileCopyrightText: 2026 Gregor Quade (u3dreal)
#
# SPDX-License-Identifier: GPL-3.0-or-later

"""
Tool-code for managing the Lumen Pro CIE sky system: setup, status,
EPW date selection, and accumulated sky.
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
    action: str = "setup"   # setup | update | status | select_epw | accumulate
    sky_type: str | None = None
    sun_altitude: float | None = None
    sun_azimuth: float | None = None
    dhi: float | None = None
    dni: float | None = None
    ground_reflection: float | None = None
    include_sun: bool | None = None
    auto_update: bool | None = None
    resolution_preset: str | None = None
    custom_width: int | None = None
    custom_height: int | None = None
    month: int | None = None
    day: int | None = None
    hour: int | None = None
    enable_accumulation: bool | None = None
    start_month: int | None = None
    start_day: int | None = None
    start_hour: float | None = None
    end_month: int | None = None
    end_day: int | None = None
    end_hour: float | None = None
    time_step: float | None = None


class Result(NamedTuple):
    status: str
    action: str | None = None
    settings: dict[str, object] | None = None
    message: str | None = None


_VALID_SKY_TYPES = {str(i) for i in range(17)}
_VALID_RES = {"LOW", "MED", "HIGH", "ULTRA", "CUSTOM"}


def _read_settings(context) -> dict[str, object]:
    scene = context.scene
    s = scene.cie_sky_settings
    return {
        "sky_type": s.sky_type,
        "sun_altitude": s.sun_altitude,
        "sun_azimuth": s.sun_azimuth,
        "dhi": s.DHI,
        "dni": s.DNI,
        "ground_reflection": s.ground_reflection,
        "include_sun": s.include_sun,
        "resolution_preset": s.resolution_preset,
        "custom_width": s.custom_width,
        "custom_height": s.custom_height,
        "auto_update": s.auto_update,
        "epw_data_loaded": s.epw_data_loaded,
        "ev_d_med": s.ev_d_med,
        "ghi": s.get_computed_ghi(),
        "epw_timestamp_info": s.epw_timestamp_info,
        "enable_accumulation": s.enable_accumulation,
        "accumulation_start_month": s.accumulation_start_month,
        "accumulation_start_day": s.accumulation_start_day,
        "accumulation_start_hour": s.accumulation_start_hour,
        "accumulation_end_month": s.accumulation_end_month,
        "accumulation_end_day": s.accumulation_end_day,
        "accumulation_end_hour": s.accumulation_end_hour,
        "time_step": s.time_step,
        "accumulation_info": s.accumulation_info,
    }


def main(params: Params) -> Result:
    import bpy  # pylint: disable=import-error,no-name-in-module

    lumen_validate()

    scene = bpy.context.scene
    if not hasattr(scene, "cie_sky_settings"):
        bpy.ops.lumenpro.setup_cie_sky_environment()
        if not hasattr(scene, "cie_sky_settings"):
            return Result(status="error", message="Failed to create CIE sky settings")

    settings = scene.cie_sky_settings

    # --- Validate enums ----------------------------------------------------
    if params.sky_type is not None and params.sky_type not in _VALID_SKY_TYPES:
        return Result(
            status="error",
            message="Invalid sky_type {!r}; expected 0-16".format(params.sky_type),
        )
    if params.resolution_preset is not None and params.resolution_preset not in _VALID_RES:
        return Result(
            status="error",
            message="Invalid resolution_preset {!r}; expected {:s}".format(
                params.resolution_preset, ", ".join(sorted(_VALID_RES))
            ),
        )

    action = params.action

    # =====================================================================
    # SETUP - full parameter update + Sky creation/update
    # =====================================================================
    if action == "setup":
        if params.sky_type is not None:
            settings.sky_type = params.sky_type
        if params.sun_altitude is not None:
            settings.sun_altitude = params.sun_altitude
        if params.sun_azimuth is not None:
            settings.sun_azimuth = params.sun_azimuth
        if params.dhi is not None:
            settings.DHI = params.dhi
        if params.dni is not None:
            settings.DNI = params.dni
        if params.ground_reflection is not None:
            settings.ground_reflection = params.ground_reflection
        if params.include_sun is not None:
            settings.include_sun = params.include_sun
        if params.auto_update is not None:
            settings.auto_update = params.auto_update
        if params.resolution_preset is not None:
            settings.resolution_preset = params.resolution_preset
        if params.custom_width is not None:
            settings.custom_width = params.custom_width
        if params.custom_height is not None:
            settings.custom_height = params.custom_height

        # Ensure sky is set up.
        try:
            bpy.ops.lumenpro.setup_cie_sky_environment()
        except RuntimeError as ex:
            if "already exists" not in str(ex).lower():
                return Result(status="error", message=str(ex))

        bpy.ops.lumenpro.update_cie_sky()

    # =====================================================================
    # UPDATE - just regenerate the texture
    # =====================================================================
    elif action == "update":
        bpy.ops.lumenpro.update_cie_sky()

    # =====================================================================
    # STATUS - read-only
    # =====================================================================
    elif action == "status":
        pass  # just read below

    # =====================================================================
    # SELECT_EPW - jump to a weather data point
    # =====================================================================
    elif action == "select_epw":
        if not settings.epw_data_loaded:
            return Result(
                status="error",
                message="No EPW data loaded. Use lumen_load_epw(filepath=...) first.",
            )
        m = params.month or 1
        d = params.day or 1
        h = params.hour if params.hour is not None else 12
        try:
            bpy.ops.lumenpro.select_epw_data_point(month=m, day=d, hour=h)
        except RuntimeError as ex:
            return Result(status="error", message=str(ex))

    # =====================================================================
    # ACCUMULATE - configure + run accumulated sky
    # =====================================================================
    elif action == "accumulate":
        if not settings.epw_data_loaded:
            return Result(
                status="error",
                message="No EPW data loaded. Use lumen_load_epw(filepath=...) first.",
            )
        if params.enable_accumulation is not None:
            settings.enable_accumulation = params.enable_accumulation
        if params.start_month is not None:
            settings.accumulation_start_month = max(1, min(12, params.start_month))
        if params.start_day is not None:
            settings.accumulation_start_day = max(1, min(31, params.start_day))
        if params.start_hour is not None:
            settings.accumulation_start_hour = max(0.0, min(24.0, params.start_hour))
        if params.end_month is not None:
            settings.accumulation_end_month = max(1, min(12, params.end_month))
        if params.end_day is not None:
            settings.accumulation_end_day = max(1, min(31, params.end_day))
        if params.end_hour is not None:
            settings.accumulation_end_hour = max(0.0, min(24.0, params.end_hour))
        if params.time_step is not None:
            settings.time_step = max(0.0167, params.time_step)

        if not settings.enable_accumulation:
            settings.enable_accumulation = True

        try:
            # Use INVOKE_DEFAULT so the modal operator runs in the background
            # (progress bar + ESC cancel) and returns instantly.
            bpy.ops.lumenpro.calculate_accumulated_sky("INVOKE_DEFAULT")
        except RuntimeError as ex:
            return Result(status="error", message=str(ex))
        # Return immediately - the modal operator processes in the background.
        return Result(
            status="ok",
            action=action,
            settings=_read_settings(bpy.context),
            message="Accumulation started in the background (ESC to cancel, use status to check progress)",
        )

    else:
        return Result(
            status="error",
            message="Invalid action {!r}; expected setup | update | status | select_epw | accumulate".format(action),
        )

    # =====================================================================
    # Build result
    # =====================================================================
    try:
        out = _read_settings(bpy.context)
    except Exception as ex:
        return Result(status="error", action=action, message=str(ex))

    return Result(status="ok", action=action, settings=out)
