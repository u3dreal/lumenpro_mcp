# SPDX-FileCopyrightText: 2026 Gregor Quade (u3dreal)
#
# SPDX-License-Identifier: GPL-3.0-or-later

# pylint: disable=C0114  # See tool doc-string.

"""Pure-Python lighting layout planner for Lumen Pro MCP.

The planner is deterministic and does not touch Blender. It uses the lumen
method with a utilization factor (UF) and a spacing-to-mounting-height ratio.
"""

__all__ = (
    "plan_lighting",
    "register",
)

import math

from mcp.server.fastmcp import FastMCP  # pylint: disable=import-error,no-name-in-module
from mcp.types import ToolAnnotations  # pylint: disable=import-error,no-name-in-module


def _clamp(value: float, low: float, high: float) -> float:
    return max(low, min(high, value))


def _point3(value: list[float]) -> list[float] | None:
    if not isinstance(value, (list, tuple)) or len(value) != 3:
        return None
    try:
        return [float(component) for component in value]
    except (TypeError, ValueError):
        return None


def _vector3(value: list[float]) -> list[float] | None:
    vector = _point3(value)
    if vector is None:
        return None
    length = math.sqrt(sum(component * component for component in vector))
    if length < 1e-12:
        return None
    return [component / length for component in vector]


def _estimate_utilization_factor(
    room_index: float,
    ceiling_reflectance: float,
    wall_reflectance: float,
    floor_reflectance: float,
) -> float:
    """Rough direct-luminaire UF estimate from room index and reflectances."""
    base = 0.35 + 0.40 * (1.0 - math.exp(-room_index / 1.2))
    weighted = (
        ceiling_reflectance * 0.35
        + wall_reflectance * 0.45
        + floor_reflectance * 0.20
    )
    return _clamp(base + 0.25 * (weighted - 0.51), 0.25, 0.85)


def plan_lighting(
    target_lux: float,
    lumens_per_luminaire: float,
    room_length: float,
    room_width: float,
    mounting_height: float,
    ceiling_clearance: float = 0.05,
    room_area: float | None = None,
    utilization_factor: float | None = None,
    spacing_ratio: float | None = None,
    max_spacing: float | None = None,
    ceiling_reflectance: float = 0.7,
    wall_reflectance: float = 0.5,
    floor_reflectance: float = 0.2,
    target_uniformity: float | None = None,
    room_origin: list[float] | None = None,
    room_axis_u: list[float] | None = None,
    room_axis_v: list[float] | None = None,
    normal: list[float] | None = None,
) -> dict[str, object]:
    """Compute a preliminary luminaire layout for a room.

    Returns count, spacing, mounting-height assumptions, predicted mean lux,
    and room/world positions. This uses the lumen method only; uniformity and
    standards compliance must be verified by baking and reading a Lumen Graph.
    Lumen Pro lights already apply the maintenance factor, so MF is not applied
    again here.
    """
    if target_lux <= 0.0:
        return {"status": "error", "message": "target_lux must be greater than 0"}
    if lumens_per_luminaire <= 0.0:
        return {"status": "error", "message": "lumens_per_luminaire must be greater than 0"}
    if room_length <= 0.0 or room_width <= 0.0:
        return {"status": "error", "message": "room_length and room_width must be greater than 0"}
    if mounting_height <= 0.0:
        return {"status": "error", "message": "mounting_height must be greater than 0"}
    if ceiling_clearance < 0.0:
        return {"status": "error", "message": "ceiling_clearance must be zero or greater"}
    if ceiling_clearance >= mounting_height:
        return {
            "status": "error",
            "message": "ceiling_clearance must be less than mounting_height",
        }
    placement_height = mounting_height - ceiling_clearance

    effective_area = room_length * room_width if room_area is None else room_area
    if effective_area <= 0.0:
        return {"status": "error", "message": "room_area must be greater than 0"}

    if not 0.0 <= ceiling_reflectance <= 1.0:
        return {"status": "error", "message": "ceiling_reflectance must be between 0 and 1"}
    if not 0.0 <= wall_reflectance <= 1.0:
        return {"status": "error", "message": "wall_reflectance must be between 0 and 1"}
    if not 0.0 <= floor_reflectance <= 1.0:
        return {"status": "error", "message": "floor_reflectance must be between 0 and 1"}
    if target_uniformity is not None and not 0.0 <= target_uniformity <= 1.0:
        return {"status": "error", "message": "target_uniformity must be between 0 and 1"}

    warnings: list[str] = []
    room_index = (
        room_length * room_width
        / (mounting_height * (room_length + room_width))
    )
    if utilization_factor is None:
        uf = _estimate_utilization_factor(
            room_index,
            ceiling_reflectance,
            wall_reflectance,
            floor_reflectance,
        )
        uf_source = "estimated"
        warnings.append(
            "Utilization factor was estimated from room index and reflectances; "
            "replace it with manufacturer or utilization-table data when available."
        )
    else:
        if not 0.0 < utilization_factor <= 1.0:
            return {"status": "error", "message": "utilization_factor must be between 0 and 1"}
        uf = utilization_factor
        uf_source = "provided"

    if spacing_ratio is not None and max_spacing is not None:
        return {"status": "error", "message": "Provide spacing_ratio or max_spacing, not both"}
    if max_spacing is not None:
        if max_spacing <= 0.0:
            return {"status": "error", "message": "max_spacing must be greater than 0"}
        spacing_limit = max_spacing
        spacing_ratio_source = "max_spacing"
    else:
        requested_ratio = 1.2 if spacing_ratio is None else spacing_ratio
        if requested_ratio <= 0.0:
            return {"status": "error", "message": "spacing_ratio must be greater than 0"}
        spacing_limit = requested_ratio * mounting_height
        spacing_ratio_source = "provided" if spacing_ratio is not None else "default"
        if spacing_ratio is None:
            warnings.append(
                "Spacing ratio was not provided; used default 1.20. "
                "Use the manufacturer spacing-to-height ratio or max_spacing for better uniformity."
            )

    flux_count = max(
        1,
        math.ceil(
            target_lux * effective_area / (lumens_per_luminaire * uf) - 1e-9
        ),
    )
    if flux_count > 100000:
        return {
            "status": "error",
            "message": "Required luminaire count exceeds 100000; check target lux, lumens and UF",
        }

    columns = max(1, math.ceil(room_length / spacing_limit - 1e-9))
    rows = max(1, math.ceil(room_width / spacing_limit - 1e-9))
    while columns * rows < flux_count:
        spacing_u = room_length / columns
        spacing_v = room_width / rows
        if spacing_u >= spacing_v:
            columns += 1
        else:
            rows += 1

    layout_count = columns * rows
    spacing_u = room_length / columns
    spacing_v = room_width / rows
    actual_max_spacing = max(spacing_u, spacing_v)
    actual_spacing_ratio = actual_max_spacing / mounting_height
    predicted_mean_lux = layout_count * lumens_per_luminaire * uf / effective_area

    if abs(effective_area - room_length * room_width) > max(
        1e-4, room_length * room_width * 0.02
    ):
        warnings.append(
            "room_area differs from room_length*room_width; flux uses room_area while "
            "layout uses room_length and room_width. Check non-rectangular or open footprints."
        )
    if target_uniformity is not None:
        warnings.append(
            "Uniformity target is not guaranteed by the average illuminance formula; "
            "bake the Lumen Graph and inspect min/mean and min/max after placing lights."
        )
    if ceiling_clearance > 0.0:
        warnings.append(
            "World positions are placed {:.3f} m below the mounting plane "
            "(ceiling_clearance {:.3f} m) so lights do not sit inside the ceiling; "
            "set ceiling_clearance=0 to place them exactly at mounting_height.".format(
                ceiling_clearance, ceiling_clearance
            )
        )
    warnings.append(
        "Lumen Pro lights already apply the maintenance factor; do not multiply lumens by MF again."
    )

    positions_room: list[list[float]] = []
    for row_index in range(rows):
        position_v = (row_index + 0.5) * spacing_v - room_width * 0.5
        for column_index in range(columns):
            position_u = (column_index + 0.5) * spacing_u - room_length * 0.5
            positions_room.append(
                [round(position_u, 6), round(position_v, 6)]
            )

    positions_world: list[list[float]] | None = None
    if room_origin is not None and room_axis_u is not None and room_axis_v is not None:
        origin = _point3(room_origin)
        axis_u = _vector3(room_axis_u)
        axis_v = _vector3(room_axis_v)
        normal_vector = _vector3(normal) if normal is not None else None
        if origin is None or axis_u is None or axis_v is None or (
            normal is not None and normal_vector is None
        ):
            warnings.append(
                "World frame was not valid (need 3D origin and unit axes); returning room coordinates only."
            )
        else:
            if normal_vector is None:
                cross = [
                    axis_u[1] * axis_v[2] - axis_u[2] * axis_v[1],
                    axis_u[2] * axis_v[0] - axis_u[0] * axis_v[2],
                    axis_u[0] * axis_v[1] - axis_u[1] * axis_v[0],
                ]
                normal_vector = _vector3(cross)
            if normal_vector is None:
                warnings.append(
                    "Could not derive normal from room axes; returning room coordinates only."
                )
            else:
                positions_world = []
                for position in positions_room:
                    position_u, position_v = position
                    point = [
                        origin[0]
                        + axis_u[0] * position_u
                        + axis_v[0] * position_v
                        + normal_vector[0] * placement_height,
                        origin[1]
                        + axis_u[1] * position_u
                        + axis_v[1] * position_v
                        + normal_vector[1] * placement_height,
                        origin[2]
                        + axis_u[2] * position_u
                        + axis_v[2] * position_v
                        + normal_vector[2] * placement_height,
                    ]
                    positions_world.append([round(component, 6) for component in point])
    elif any(value is not None for value in (room_origin, room_axis_u, room_axis_v, normal)):
        warnings.append(
            "World frame incomplete (need room_origin, room_axis_u and room_axis_v); "
            "returning room coordinates only."
        )

    return {
        "status": "ok",
        "plan": {
            "target_lux": target_lux,
            "count": layout_count,
            "flux_based_count": flux_count,
            "count_reason": "spacing" if layout_count > flux_count else "flux",
            "rows": rows,
            "columns": columns,
            "predicted_mean_lux": round(predicted_mean_lux, 3),
            "predicted_mean_over_target": round(
                predicted_mean_lux / target_lux, 3
            ),
            "room_length": room_length,
            "room_width": room_width,
            "room_area": effective_area,
            "mounting_height": mounting_height,
            "ceiling_clearance": round(ceiling_clearance, 4),
            "placement_height": round(placement_height, 4),
            "room_index": round(room_index, 4),
            "utilization_factor": round(uf, 4),
            "utilization_factor_source": uf_source,
            "spacing_ratio_requested": spacing_ratio,
            "spacing_ratio_source": spacing_ratio_source,
            "spacing_ratio_actual": round(actual_spacing_ratio, 4),
            "spacing_u": round(spacing_u, 4),
            "spacing_v": round(spacing_v, 4),
            "max_spacing": round(actual_max_spacing, 4),
            "edge_distance_u": round(spacing_u * 0.5, 4),
            "edge_distance_v": round(spacing_v * 0.5, 4),
            "lumens_per_luminaire": lumens_per_luminaire,
            "target_uniformity": target_uniformity,
        },
        "positions_room_uv": positions_room,
        "positions_world": positions_world,
        "warnings": warnings,
    }


def register(mcp: FastMCP) -> None:
    @mcp.tool(
        annotations=ToolAnnotations(
            title="Plan Lighting Layout",
            readOnlyHint=True,
        )
    )
    def lumen_plan_lighting(
        target_lux: float,
        lumens_per_luminaire: float,
        room_length: float,
        room_width: float,
        mounting_height: float,
        ceiling_clearance: float = 0.05,
        room_area: float | None = None,
        utilization_factor: float | None = None,
        spacing_ratio: float | None = None,
        max_spacing: float | None = None,
        ceiling_reflectance: float = 0.7,
        wall_reflectance: float = 0.5,
        floor_reflectance: float = 0.2,
        target_uniformity: float | None = None,
        room_origin: list[float] | None = None,
        room_axis_u: list[float] | None = None,
        room_axis_v: list[float] | None = None,
        normal: list[float] | None = None,
    ) -> dict[str, object]:
        """
        Plan a preliminary luminaire layout with the lumen method (no Blender changes).

        Inputs are in metres and lux. *mounting_height* is the distance from the work
        plane to the luminaire mounting plane. *ceiling_clearance* lowers world
        positions below that mounting plane (default 0.05 m) so lights do not sit
        inside the ceiling when ceiling height is used as mounting height. Set it to
        0 for exact mounting-plane positions. *room_length* and *room_width* define
        the rectangular layout grid. *room_area* defaults to length*width; pass the
        measured full room area for a non-rectangular room. Pass *utilization_factor*
        (UF/CU) and *spacing_ratio* (S/H) from manufacturer data when available;
        otherwise they are estimated and flagged in warnings. *max_spacing* overrides
        *spacing_ratio*. Optional *room_origin*, *room_axis_u*, *room_axis_v* and
        *normal* (from lumen_measure_room's frame) produce world positions for
        lumen_place_ies_light. Returns count, spacing, predicted mean lux, room UV
        positions and optional world positions. Uniformity and standard compliance
        must still be checked by baking a Lumen Graph. Lumen Pro lights already apply
        the maintenance factor; do not multiply lumens by MF again.
        """
        return plan_lighting(
            target_lux=target_lux,
            lumens_per_luminaire=lumens_per_luminaire,
            room_length=room_length,
            room_width=room_width,
            mounting_height=mounting_height,
            ceiling_clearance=ceiling_clearance,
            room_area=room_area,
            utilization_factor=utilization_factor,
            spacing_ratio=spacing_ratio,
            max_spacing=max_spacing,
            ceiling_reflectance=ceiling_reflectance,
            wall_reflectance=wall_reflectance,
            floor_reflectance=floor_reflectance,
            target_uniformity=target_uniformity,
            room_origin=room_origin,
            room_axis_u=room_axis_u,
            room_axis_v=room_axis_v,
            normal=normal,
        )
