# SPDX-FileCopyrightText: 2026 Gregor Quade (u3dreal)
#
# SPDX-License-Identifier: GPL-3.0-or-later

"""
Tests for the pure-Python lighting planner.

Does not require Blender. Run with::

    python -m unittest tests.test_light_planner -v
"""

__all__ = ()

import importlib
import os
import sys
import unittest
from typing import Any

_REPO_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def _import_planner() -> Any:
    if _REPO_DIR not in sys.path:
        sys.path.insert(0, _REPO_DIR)
    return importlib.import_module("lumcp.tools.lumen_plan_lighting")


class TestLightPlanner(unittest.TestCase):
    _planner: Any

    @classmethod
    def setUpClass(cls) -> None:
        cls._planner = _import_planner()

    def test_basic_layout(self) -> None:
        result = self._planner.plan_lighting(
            target_lux=300.0,
            lumens_per_luminaire=2000.0,
            room_length=10.0,
            room_width=8.0,
            mounting_height=2.25,
            utilization_factor=0.6,
            spacing_ratio=1.2,
        )
        self.assertEqual(result["status"], "ok")
        plan = result["plan"]
        self.assertEqual(plan["count"], 20)
        self.assertEqual(plan["columns"], 5)
        self.assertEqual(plan["rows"], 4)
        self.assertAlmostEqual(plan["predicted_mean_lux"], 300.0, places=3)
        self.assertEqual(len(result["positions_room_uv"]), 20)
        self.assertIsNone(result["positions_world"])
        self.assertEqual(plan["count_reason"], "flux")

    def test_world_positions_follow_frame(self) -> None:
        result = self._planner.plan_lighting(
            target_lux=500.0,
            lumens_per_luminaire=3000.0,
            room_length=4.0,
            room_width=2.0,
            mounting_height=2.0,
            utilization_factor=0.75,
            max_spacing=2.0,
            room_origin=[1.0, 2.0, 3.0],
            room_axis_u=[1.0, 0.0, 0.0],
            room_axis_v=[0.0, 1.0, 0.0],
            normal=[0.0, 0.0, 1.0],
        )
        self.assertEqual(result["status"], "ok")
        uv = result["positions_room_uv"]
        world = result["positions_world"]
        self.assertIsNotNone(world)
        self.assertEqual(len(world), len(uv))
        for (u_value, v_value), (x_value, y_value, z_value) in zip(uv, world):
            self.assertAlmostEqual(x_value, 1.0 + u_value, places=5)
            self.assertAlmostEqual(y_value, 2.0 + v_value, places=5)
            self.assertAlmostEqual(z_value, 4.95, places=5)

    def test_ceiling_clearance_lowers_lights(self) -> None:
        default_result = self._planner.plan_lighting(
            target_lux=300.0,
            lumens_per_luminaire=2000.0,
            room_length=4.0,
            room_width=2.0,
            mounting_height=2.0,
            utilization_factor=0.7,
            spacing_ratio=1.2,
            room_origin=[0.0, 0.0, 0.0],
            room_axis_u=[1.0, 0.0, 0.0],
            room_axis_v=[0.0, 1.0, 0.0],
            normal=[0.0, 0.0, 1.0],
        )
        self.assertEqual(default_result["status"], "ok")
        plan = default_result["plan"]
        self.assertAlmostEqual(plan["placement_height"], 1.95, places=5)
        for point in default_result["positions_world"]:
            self.assertAlmostEqual(point[2], 1.95, places=5)
        warnings = "\n".join(default_result["warnings"])
        self.assertIn("ceiling_clearance", warnings)

        exact_result = self._planner.plan_lighting(
            target_lux=300.0,
            lumens_per_luminaire=2000.0,
            room_length=4.0,
            room_width=2.0,
            mounting_height=2.0,
            ceiling_clearance=0.0,
            utilization_factor=0.7,
            spacing_ratio=1.2,
            room_origin=[0.0, 0.0, 0.0],
            room_axis_u=[1.0, 0.0, 0.0],
            room_axis_v=[0.0, 1.0, 0.0],
            normal=[0.0, 0.0, 1.0],
        )
        self.assertEqual(exact_result["status"], "ok")
        for point in exact_result["positions_world"]:
            self.assertAlmostEqual(point[2], 2.0, places=5)
        bad_result = self._planner.plan_lighting(
            target_lux=300.0,
            lumens_per_luminaire=2000.0,
            room_length=4.0,
            room_width=2.0,
            mounting_height=2.0,
            ceiling_clearance=2.0,
            utilization_factor=0.7,
            spacing_ratio=1.2,
        )
        self.assertEqual(bad_result["status"], "error")

    def test_estimated_uf_and_default_spacing_warn(self) -> None:
        result = self._planner.plan_lighting(
            target_lux=300.0,
            lumens_per_luminaire=2000.0,
            room_length=10.0,
            room_width=8.0,
            mounting_height=2.25,
        )
        self.assertEqual(result["status"], "ok")
        plan = result["plan"]
        self.assertEqual(plan["utilization_factor_source"], "estimated")
        self.assertEqual(plan["spacing_ratio_source"], "default")
        warnings = "\n".join(result["warnings"])
        self.assertIn("Utilization factor was estimated", warnings)
        self.assertIn("Spacing ratio was not provided", warnings)

    def test_spacing_limit_controls_count(self) -> None:
        result = self._planner.plan_lighting(
            target_lux=100.0,
            lumens_per_luminaire=5000.0,
            room_length=6.0,
            room_width=4.0,
            mounting_height=2.0,
            utilization_factor=0.7,
            max_spacing=1.5,
        )
        self.assertEqual(result["status"], "ok")
        plan = result["plan"]
        self.assertEqual(plan["count_reason"], "spacing")
        self.assertGreater(plan["count"], plan["flux_based_count"])
        self.assertLessEqual(plan["max_spacing"], 1.5 + 1e-6)

    def test_room_area_difference_warns(self) -> None:
        result = self._planner.plan_lighting(
            target_lux=300.0,
            lumens_per_luminaire=2000.0,
            room_length=10.0,
            room_width=8.0,
            room_area=60.0,
            mounting_height=2.25,
            utilization_factor=0.6,
            spacing_ratio=1.2,
        )
        self.assertEqual(result["status"], "ok")
        warnings = "\n".join(result["warnings"])
        self.assertIn("room_area differs", warnings)

    def test_invalid_inputs(self) -> None:
        invalid = self._planner.plan_lighting(
            target_lux=-1.0,
            lumens_per_luminaire=2000.0,
            room_length=10.0,
            room_width=8.0,
            mounting_height=2.25,
        )
        self.assertEqual(invalid["status"], "error")
        both_spacing = self._planner.plan_lighting(
            target_lux=300.0,
            lumens_per_luminaire=2000.0,
            room_length=10.0,
            room_width=8.0,
            mounting_height=2.25,
            spacing_ratio=1.2,
            max_spacing=2.5,
        )
        self.assertEqual(both_spacing["status"], "error")
