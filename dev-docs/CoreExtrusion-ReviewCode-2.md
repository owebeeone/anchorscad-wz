# Core extrusion — CODE-AXIS REVIEW

**Review object:** Round 2, amended `dev-docs/CoreExtrusion-DRAFT.md` at `510fe4485fea254af2a48d9df986d0b3cfa2b686`  
**Baseline:** `d6f2e85231abea18bdadf5c1d4716d8a4aac3173`, original `fa3f92e47ce90bda4886a673ca6538f1e0c3fb0a`. Read checkout and `git diff HEAD^ HEAD`.  
**Date:** 2026-12-22  
**Axis:** Architecture, interfaces, call paths and compatibility. Independent, adversarial, read-only. Nothing here relies on the parallel axis. Filed verbatim by the lane owner.

**Verdict: GO** — No open P0/P1/P2. One bounded P3 remains.

## Prior-finding closure table

| ID | Disposition claimed | Verified on corrected tree | Status |
|---|---|---|---|
| P2-1 | Effective cutter attributes | Original arc, `path_fn=64,fn=5,h=1`, redundant `tranZ(100)` cut. Both routes retain volume 6.280662295 and maximum Y 2. | Closed |
| P2-2 | Sample implicit closure | Original A, cyclic shift and explicit closure, `fn=8,h=10,slices=5,twist=90`. Identical volume and Z=1 area within each route. Native 156.457250/15.489844, polyhedron 158.316733/15.762961. | Closed |

## Changed-range analysis

Shared line sampling, transformed arc metadata and handedness, cutter bounds, collapsed terminal layer welding and SCAD-specific winding match the dispositions. The private polyhedron subclass changes serialization locally. No dependency changes or unauthorized expansion. P3-1 is **nonarchitectural**.

## 0. Evidence base

Exact HEAD and empty porcelain before and after. Read DRAFT, prior Code report, second merged plan, changed tests, `extrude.py:958–1060,1439–1458,1827–1838,2643–2814,3259–3360`, `extrude_flex.py:417–462`, renderer model defaults and Python OpenSCAD `base.py:688–849`. Workzone Python `-I -B` imported `round2/src/anchorscad`. Geometry suite **118 passed**, including all four `test_clipped_islands` combinations. Additional in-memory probes below.

## Problem, requirement provenance, and scope

The amended operator directive authorizes fixing Core extrusion and repeating review. Incorrect clipping, closure-dependent material and opposite serialization winding justify the local changes. Core owns profile sampling, terminal transforms and face submission. Existing Python OpenSCAD and Manifold suffice as reference dependencies. No new prerequisite identified.

## 1. Findings

### [P3-1] Floating-point terminal scale occasionally bypasses apex welding

`extrude.py:2711–2719,3345–3356`, analogous `extrude_flex.py:446–456`. For `profile(square(-2,-2,4))`, `LinearExtrude(h=2,twist=45,slices=49,scale=(0,0),fn=4,use_polyhedrons=True)`, incremental scale arithmetic leaves two tiny nonzero axes. Relative matrix rank remains two. Serialized geometry contains 16 terminal vertices instead of one. Rendering emits divide-by-zero and invalid division warnings at `m3dapi.py:1751`. Adjacent 48 and 50 slices produce one apex without warnings. Manifold still reports NoError and plausible positive volume 10.673921, so no demonstrated material loss. Use exact requested scale for the final transform. Regress 48/49/50 slices on both linear implementations, checking one apex and no numerical warnings.

## 2. Invariant analysis

SCAD face integration gave cutter/body signed volumes −24/−48, negative quarter-turn −74.914684 and flexible ridge −16. Corresponding Manifold outputs were +24, +74.914684 and +16. Repeated serialization and cloned serialization matched. Concave ridge probes retained volume 10 across both routes and six resolutions.

## 3. Risks and next action

External CLI verification belongs to the owner. Record P3-1 for follow-up and proceed to the owner’s gate decision.
