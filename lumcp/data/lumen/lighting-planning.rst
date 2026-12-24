.. _lighting-planning:

Lighting Planning Guide
=======================

Plan first, then execute
------------------------

For a lighting layout, calculate the preliminary plan before placing lights.
Use the existing Lumen Graph (analysis plane) as the reference work plane. Do
not invent a room origin or mounting height. Measure the room, show the
assumptions and calculated layout to the user, and wait for confirmation before
placing lights or baking.

Measure the room
----------------

Call ``lumen_measure_room`` on the selected or named Lumen Graph. It returns:

- Full room length and width from the pre-inset graph footprint when the graph
  was created with Texture Grid from Faces. Existing graphs without room
  context fall back to the graph dimensions.
- Full room area and graph area. An inset graph covers only part of the room;
  use full room dimensions for layout and graph area for local lux statistics.
- Work-plane world frame: room center, axes, and normal. Use this frame with
  the planner to get world positions for ``lumen_place_ies_light``.
- Work-plane height and current graph lux stats when baked.
- Ceiling height above the work plane from vertical raycasts in world +Z,
  independent of the graph normal. Consistent hits give a flat ceiling median.
  Varying hits report a sloped or multi-level range. If raycasts fail, source
  object bounds may give an estimate; otherwise ask the user for a mounting
  height.

If the ceiling is sloped, multi-level, or only partly hit, report the range
and ask the user which luminaire mounting height to use. If room context is
missing on an inset graph, ask the user for the full room length and width.

Ask for project inputs
----------------------

Before calculating, establish:

- Target illuminance in lux and the standard or criterion. For example,
  DIN EN 12464-1 often uses 300 lx for offices and 500 lx for detailed work.
- Luminaire luminous flux in lumens from the IES, LDT, or GLDF profile.
- Utilization factor (UF or CU), if the manufacturer supplies one. It is the
  fraction of luminaire flux that reaches the work plane. If missing, the
  planner can estimate it from room index and surface reflectances, and marks
  it as estimated. Typical direct-lighting values are about 0.4 to 0.8.
- Spacing-to-mounting-height ratio (S/H) or maximum spacing from the
  manufacturer. It controls uniformity; typical values are about 0.8 to 1.5.
  If missing, the planner uses a default and warns.
- Mounting height above the work plane. If the plan is ceiling mounted, this
  is the ceiling height; for suspended luminaires subtract the suspension.
- Uniformity target, if relevant. DIN EN 12464-1 office tasks often expect
  min/mean or min/max values; uniformity must be checked by baking.
- Ceiling, wall, and floor reflectances only when estimating UF.

Formulas used by ``lumen_plan_lighting``
----------------------------------------

All lengths are in metres, areas in square metres, and flux in lumens.

- Effective room area: ``A = L * W`` for a rectangle, or the measured full
  room area for a non-rectangular room.
- Room index: ``k = L * W / (H_m * (L + W))`` where ``H_m`` is the mounting
  height above the work plane.
- Flux-based luminaire count:
  ``N_flux = ceil(E_target * A / (lumens * UF))``.
- Predicted average illuminance:
  ``E_avg = N * lumens * UF / A``.
- Maximum spacing: ``S_max = spacing_ratio * H_m``, or the provided
  ``max_spacing``.
- Layout grid: choose columns and rows so both spacings are at most ``S_max``,
  then add columns or rows until ``columns * rows >= N_flux``. Positions are
  grid cell centers at ``(col + 0.5) * spacing_u - L/2`` and
  ``(row + 0.5) * spacing_v - W/2`` relative to the room center.
- Maintenance factor: Lumen Pro luminaires apply their own maintenance factor.
  Do not multiply lumens by a second maintenance factor in the plan. The
  predicted mean may be slightly high when the light maintenance factor is
  below 1.0; verify it by baking.

Use the planner tool
--------------------

Call ``lumen_plan_lighting`` with the measured room values and project inputs.
Pass the room frame from ``lumen_measure_room`` as ``room_origin``,
``room_axis_u``, ``room_axis_v`` and ``normal`` to get ``positions_world``.
The planner lowers world positions by ``ceiling_clearance`` (default 0.05 m)
below the mounting plane so lights placed at ceiling height do not end up
inside the ceiling. Set ``ceiling_clearance=0`` for exact mounting-plane
positions. The tool returns count, rows and columns, spacings, edge distances,
predicted mean lux, placement height, room UV positions, world positions, and
warnings. Show the plan, its assumptions, and the warnings to the user. Do not
place lights until the user confirms the plan.

Execute and verify
------------------

After confirmation:

1. Place the selected IES or LDT luminaire at the planned world positions with
   ``lumen_place_ies_light``. Use the same lumens scale and aiming intended by
   the plan.
2. Bake the Lumen Graph with ``lumen_bake_graph``.
3. Read the result with ``lumen_get_graph_stats``. Compare mean lux, min/mean,
   min/max, and required percentages with the target.
4. Compute the effective utilization factor from the bake. If the light
   maintenance factor is known:
   ``UF_eff = mean_lux * A_graph / (N * lumens * MF)``. Without a known MF,
   treat ``mean_lux * A_graph / (N * lumens)`` as an apparent UF that includes
   the light maintenance factor. For an inset graph, this is a local value,
   not the whole-room UF.
5. If the result misses the target or uniformity, adjust luminaire count,
   spacing, or profile and bake again. Standards compliance requires the baked
   distribution and the complete room criteria, not the average formula alone.
