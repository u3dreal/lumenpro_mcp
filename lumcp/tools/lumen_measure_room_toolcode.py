# SPDX-FileCopyrightText: 2026 Gregor Quade (u3dreal)
#
# SPDX-License-Identifier: GPL-3.0-or-later

"""
Tool-code for measuring a Lumen Graph room context and its ceiling height.
"""

__all__ = (
    "Params",
    "Result",
    "main",
)

from typing import Any, NamedTuple


class Params(NamedTuple):
    graph_name: str | None = None
    ceiling_height: float | None = None
    raycast_samples: int = 5
    raycast_distance: float = 50.0


class Result(NamedTuple):
    status: str
    graph: dict[str, object] | None = None
    room: dict[str, object] | None = None
    frame: dict[str, object] | None = None
    ceiling: dict[str, object] | None = None
    warnings: list[str] | None = None
    message: str | None = None


def _lumen_validate() -> str:
    import bpy  # pylint: disable=import-error,no-name-in-module

    for key in list(bpy.context.preferences.addons.keys()):
        if "lumen" in key.lower():
            return str(key)
    raise RuntimeError(
        "Lumen Pro is not installed or enabled in this Blender session. "
        "Install Lumen Pro from https://lumenpro.eu/ and enable it in Preferences > Add-ons."
    )


def _read_graph_stats(obj: Any) -> dict[str, object] | None:
    if obj.get("min_lux") is None:
        return None
    return {
        "min_lux": float(obj["min_lux"]),
        "max_lux": float(obj["max_lux"]),
        "mean_lux": float(obj["mean_lux"]),
        "mmean_lux": float(obj["mmean_lux"]),
        "mmax_lux": float(obj["mmax_lux"]),
        "percent_lux_100": float(obj["percent_lux_100"]),
        "percent_lux_300": float(obj["percent_lux_300"]),
        "percent_lux_500": float(obj["percent_lux_500"]),
        "percent_lux_750": float(obj["percent_lux_750"]),
    }


def _planar_frame(normal: Any) -> tuple[Any, Any]:
    from mathutils import Vector  # pylint: disable=import-error,no-name-in-module

    n = normal.normalized()
    n = Vector(
        (
            0.0 if abs(n[0]) < 1e-6 else n[0],
            0.0 if abs(n[1]) < 1e-6 else n[1],
            0.0 if abs(n[2]) < 1e-6 else n[2],
        )
    )
    axes = [Vector((1, 0, 0)), Vector((0, 1, 0)), Vector((0, 0, 1))]
    tangent = min(axes, key=lambda axis: abs(axis.dot(n)))
    tangent = tangent - n * tangent.dot(n)
    if tangent.length < 1e-8:
        tangent = Vector((1, 0, 0))
    tangent.normalize()
    bitangent = n.cross(tangent).normalized()
    return tangent, bitangent


def _read_room_context(obj: Any) -> dict[str, object] | None:
    import json  # pylint: disable=import-outside-toplevel

    raw = obj.get("lumen_room_context")
    if raw is None:
        return None
    if isinstance(raw, str):
        try:
            data = json.loads(raw)
        except (TypeError, ValueError):
            return None
    elif isinstance(raw, dict):
        data = dict(raw)
    else:
        return None
    required = (
        "room_length",
        "room_width",
        "room_area",
        "graph_length",
        "graph_width",
        "graph_area",
        "room_center_local",
        "axis_u_local",
        "axis_v_local",
        "normal_local",
    )
    for key in required:
        if key not in data:
            return None
    for key in ("room_center_local", "axis_u_local", "axis_v_local", "normal_local"):
        vector = data[key]
        if not isinstance(vector, (list, tuple)) or len(vector) != 3:
            return None
    return data


def _fallback_room_context(obj: Any) -> dict[str, object] | None:
    import bmesh  # pylint: disable=import-error,no-name-in-module
    from mathutils import Vector  # pylint: disable=import-error,no-name-in-module

    mesh = obj.data
    bm = bmesh.new()
    bm.from_mesh(mesh)
    bm.normal_update()
    if not bm.faces:
        bm.free()
        return None
    normal = Vector((0.0, 0.0, 0.0))
    area = 0.0
    for face in bm.faces:
        face_area = face.calc_area()
        area += face_area
        normal += face.normal * face_area
    if normal.length < 1e-8:
        normal = Vector((0.0, 0.0, 1.0))
    else:
        normal.normalize()
    tangent, bitangent = _planar_frame(normal)
    u_vals = [vert.co.dot(tangent) for vert in bm.verts]
    v_vals = [vert.co.dot(bitangent) for vert in bm.verts]
    w_vals = [vert.co.dot(normal) for vert in bm.verts]
    u_min, u_max = min(u_vals), max(u_vals)
    v_min, v_max = min(v_vals), max(v_vals)
    plane_w = sum(w_vals) / max(len(w_vals), 1)
    length = max(u_max - u_min, 1e-6)
    width = max(v_max - v_min, 1e-6)
    center = (
        tangent * ((u_min + u_max) * 0.5)
        + bitangent * ((v_min + v_max) * 0.5)
        + normal * plane_w
    )
    bm.free()
    return {
        "schema": 1,
        "source_object": "",
        "source_face_count": len(mesh.polygons),
        "inset": 0.0,
        "offset": 0.0,
        "room_length": length,
        "room_width": width,
        "room_area": max(area, 1e-6),
        "graph_length": length,
        "graph_width": width,
        "graph_area": max(area, 1e-6),
        "room_center_local": list(center),
        "axis_u_local": list(tangent),
        "axis_v_local": list(bitangent),
        "normal_local": list(normal),
    }


def _find_graph(bpy: Any, graph_name: str | None) -> tuple[Any | None, str | None]:
    def is_graph(obj: Any) -> bool:
        return obj is not None and obj.type == "MESH" and obj.get("lumen_type") == "GRAPH"

    if graph_name:
        obj = bpy.data.objects.get(graph_name)
        if obj is None:
            return None, "Object {!r} not found".format(graph_name)
        if not is_graph(obj):
            return None, "Object {!r} is not a Lumen Graph".format(graph_name)
        return obj, None

    active = bpy.context.view_layer.objects.active
    if is_graph(active):
        return active, None

    selected = [obj for obj in bpy.context.selected_objects if is_graph(obj)]
    if len(selected) == 1:
        return selected[0], None

    graphs = [obj for obj in bpy.data.objects if is_graph(obj)]
    if not graphs:
        return None, "No Lumen Graph found. Create or bake an analysis plane first."
    if len(graphs) == 1:
        return graphs[0], None
    names = ", ".join(sorted(obj.name for obj in graphs))
    return None, "Multiple Lumen Graphs found; pass graph_name (one of: {})".format(names)


def _median(values: list[float]) -> float:
    ordered = sorted(values)
    middle = len(ordered) // 2
    if len(ordered) % 2:
        return ordered[middle]
    return (ordered[middle - 1] + ordered[middle]) * 0.5


def main(params: Params) -> Result:
    import math  # pylint: disable=import-outside-toplevel

    import bpy  # pylint: disable=import-error,no-name-in-module
    from mathutils import Vector  # pylint: disable=import-error,no-name-in-module

    _lumen_validate()

    graph, error = _find_graph(bpy, params.graph_name)
    if graph is None:
        return Result(status="error", message=error)

    meta = _read_room_context(graph)
    context_source = "metadata"
    if meta is None:
        meta = _fallback_room_context(graph)
        context_source = "graph_fallback"
    if meta is None:
        return Result(status="error", message="Graph {!r} has no faces".format(graph.name))

    warnings: list[str] = []
    matrix_world = graph.matrix_world
    rotation = matrix_world.to_3x3()
    room_length = float(meta["room_length"])
    room_width = float(meta["room_width"])
    room_area = float(meta["room_area"])
    graph_length = float(meta["graph_length"])
    graph_width = float(meta["graph_width"])
    graph_area = float(meta["graph_area"])
    inset = float(meta.get("inset", 0.0) or 0.0)
    offset = float(meta.get("offset", 0.0) or 0.0)

    center_local = Vector(meta["room_center_local"])
    axis_u_local = Vector(meta["axis_u_local"]).normalized()
    axis_v_local = Vector(meta["axis_v_local"]).normalized()
    normal_local = Vector(meta["normal_local"]).normalized()
    origin_world = matrix_world @ center_local
    axis_u_world = (rotation @ axis_u_local).normalized()
    axis_v_world = (rotation @ axis_v_local).normalized()
    normal_world = (rotation @ normal_local).normalized()
    if axis_u_world.length < 1e-8 or axis_v_world.length < 1e-8 or normal_world.length < 1e-8:
        return Result(status="error", message="Graph has degenerate axes")

    up_world = Vector((0.0, 0.0, 1.0))

    if context_source == "graph_fallback":
        warnings.append(
            "No room context metadata on this graph; using graph dimensions and area as the full room. "
            "If the graph is inset, ask the user for full room length and width."
        )
    if inset > 1e-6 or abs(graph_area - room_area) > max(1e-4, room_area * 0.02):
        warnings.append(
            "Graph area differs from the full selected footprint because of inset or shape; "
            "planner uses full room dimensions for layout and graph area only for baked statistics."
        )

    ceiling: dict[str, object]
    if params.ceiling_height is not None and params.ceiling_height > 0.0:
        ceiling = {
            "height_above_work_plane": float(params.ceiling_height),
            "height_source": "user",
            "needs_user_input": False,
        }
    else:
        sample_count = max(1, min(int(params.raycast_samples), 25))
        grid_n = max(1, math.ceil(math.sqrt(sample_count)))
        fractions = [(index + 0.5) / grid_n for index in range(grid_n)]
        depsgraph = bpy.context.evaluated_depsgraph_get()
        scene = bpy.context.scene
        heights: list[float] = []
        hit_objects: set[str] = set()
        attempted = 0
        raycast_distance = max(float(params.raycast_distance), 0.1)
        for frac_v in fractions:
            for frac_u in fractions:
                if attempted >= sample_count:
                    break
                attempted += 1
                sample = (
                    origin_world
                    + axis_u_world * ((frac_u - 0.5) * room_length)
                    + axis_v_world * ((frac_v - 0.5) * room_width)
                )
                ray_origin = sample + up_world * 0.005
                for _ in range(8):
                    result, location, _hit_normal, _index, hit_obj, _matrix = scene.ray_cast(
                        depsgraph, ray_origin, up_world, distance=raycast_distance
                    )
                    if not result:
                        break
                    if hit_obj is not None and (
                        hit_obj == graph or hit_obj.get("lumen_type") == "GRAPH"
                    ):
                        ray_origin = location + up_world * 0.01
                        continue
                    height = float((location - sample).dot(up_world))
                    if height > 0.01:
                        heights.append(height)
                        if hit_obj is not None:
                            hit_objects.add(hit_obj.name)
                    break
        if heights:
            median_height = _median(heights)
            min_height = min(heights)
            max_height = max(heights)
            spread = max_height - min_height
            varying = spread > max(0.25, median_height * 0.15)
            ceiling = {
                "height_above_work_plane": median_height,
                "height_min": min_height,
                "height_max": max_height,
                "height_spread": spread,
                "variation": "sloped_or_multi_level" if varying else "flat",
                "height_source": "planner_ray",
                "sample_count": attempted,
                "hit_count": len(heights),
                "hit_objects": sorted(hit_objects),
                "needs_user_input": varying or len(heights) < attempted,
            }
            if varying:
                warnings.append(
                    "Ceiling raycast hits vary from {:.3f} m to {:.3f} m; report the range and ask the user "
                    "for the intended luminaire mounting height.".format(min_height, max_height)
                )
            elif len(heights) < attempted:
                warnings.append(
                    "Only {}/{} ceiling raycasts hit geometry; confirm the ceiling height with the user."
                    .format(len(heights), attempted)
                )
        else:
            estimate = None
            source_name = meta.get("source_object")
            source_obj = bpy.data.objects.get(source_name) if source_name else None
            if source_obj is not None and source_obj.type == "MESH":
                max_distance = None
                for corner in source_obj.bound_box:
                    world_corner = source_obj.matrix_world @ Vector(corner)
                    distance = float((world_corner - origin_world).dot(up_world))
                    if max_distance is None or distance > max_distance:
                        max_distance = distance
                if max_distance is not None and max_distance > 0.1:
                    estimate = max_distance
            if estimate is not None:
                ceiling = {
                    "height_above_work_plane": estimate,
                    "height_source": "source_bounds",
                    "estimated": True,
                    "needs_user_input": True,
                }
                warnings.append(
                    "No ceiling was hit by raycast; using source object bounds as an estimate ({:.3f} m). "
                    "Ask the user for the mounting height above the work plane.".format(estimate)
                )
            else:
                ceiling = {
                    "height_above_work_plane": None,
                    "height_source": "unknown",
                    "needs_user_input": True,
                }
                warnings.append(
                    "No ceiling was hit by raycast and source bounds gave no estimate. "
                    "Ask the user for the mounting height above the work plane."
                )

    graph_info: dict[str, object] = {
        "name": graph.name,
        "length": graph_length,
        "width": graph_width,
        "area": graph_area,
        "inset": inset,
        "offset": offset,
        "stats": _read_graph_stats(graph),
        "work_plane_z": float(origin_world.z) if abs(normal_world.z) > 0.95 else None,
    }
    room_info: dict[str, object] = {
        "length": room_length,
        "width": room_width,
        "area": room_area,
        "context_source": context_source,
        "source_object": meta.get("source_object") or None,
        "source_face_count": meta.get("source_face_count"),
        "graph_to_room_area_ratio": graph_area / room_area if room_area > 0 else None,
    }
    frame_info: dict[str, object] = {
        "room_origin_world": [float(value) for value in origin_world],
        "room_axis_u_world": [float(value) for value in axis_u_world],
        "room_axis_v_world": [float(value) for value in axis_v_world],
        "normal_world": [float(value) for value in normal_world],
        "room_origin_local": [float(value) for value in center_local],
        "axis_u_local": [float(value) for value in axis_u_local],
        "axis_v_local": [float(value) for value in axis_v_local],
        "normal_local": [float(value) for value in normal_local],
    }
    return Result(
        status="ok",
        graph=graph_info,
        room=room_info,
        frame=frame_info,
        ceiling=ceiling,
        warnings=warnings,
    )
