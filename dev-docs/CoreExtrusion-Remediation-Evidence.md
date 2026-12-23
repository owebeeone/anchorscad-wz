# AnchorSCAD Core extrusion remediation evidence

The review authority is the operator's instruction to fix the extrusion issues and run the review loop again. The amended DRAFTs supersede the original baseline's test-only limit. All checkpoint commits are local to independent copies, outside the live Core index. No published dependencies, migration originals or workzone membership were modified.

| Revision | Independent snapshot | Evidence |
|---|---|---|
| Original | `fa3f92e47ce90bda4886a673ca6538f1e0c3fb0a` | [72 geometry cases](CoreExtrusion-Evidence.md), 45 failures |
| First correction | `d6f2e85231abea18bdadf5c1d4716d8a4aac3173` | [97 focused](../artifacts/extrusion-review/focused.log) passed. [171 passed, 15 failed](../artifacts/extrusion-review/round1-full.log) in Core. |
| Second correction | `510fe4485fea254af2a48d9df986d0b3cfa2b686` | 118 focused passed on all three versions. [192 passed, 15 failed](../artifacts/extrusion-review/round2-full.log) in Core. |

## Review sequence

Round 1 changed the shared contour path. Replacement reviewers reran the original examples, closed fourteen reports covering twelve roots, verified the four-island case and identified six additional bounded issues. See [Code](CoreExtrusion-ReviewCode-1.md), [State](CoreExtrusion-ReviewState-1.md) and the [second remediation plan](CoreExtrusion-RemPlan-2.md).

Thirteen of the next eighteen tests [failed before corrections](../artifacts/extrusion-review/before2.log). Three more [detected wrong SCAD winding](../artifacts/extrusion-review/pre-orientation.log) in standalone polyhedra. The shared SCAD serialization path, cap construction and cutter sampling call graph warranted fresh independent reviewers for round 2. Reviewers read the exact committed object and their assigned prior counterexamples.

## Configuration and comparison

Windows, Manifold 4.0.0. Focused snapshot runs on [Python 3.10](../artifacts/extrusion-review/round2-310.log), [3.12](../artifacts/extrusion-review/round2-312.log) and [3.15](../artifacts/extrusion-review/round2-315.log). The 3.10 and 3.15 runs used separate environments with the published Python OpenSCAD 2.3.1. The full run used the workzone's 3.12 environment. PyOpenGL emits a configuration warning. No GUI interaction required.

All 161 original test names remain. The full suite retained all 97 original passes, recovered 49 failures and passed all 46 additional cases. The remaining 15 failures are the same 12 graph snapshot comparisons and three missing inherited attributes in lazy named shapes including the funnel SVG setup. See [baseline JUnit](../artifacts/extrusion-review/all.xml) and [revised JUnit](../artifacts/extrusion-review/round2-full.xml). No skips or expected failures added.

The [live file hashes](../artifacts/extrusion-review/round2-hashes.json) match the frozen copy. The original migration manifest differs only for two extrusion source files, two extrusion test files and seven updated test source line references in the construction HTML. The new geometry suite is additional. No geometry golden was regenerated.

## Export checks

[Reproducible Windows CLI smoke script](../artifacts/extrusion-review/cli_smoke.py) and [results](../artifacts/extrusion-review/cli2.log). OpenSCAD 2021.01 rendered standalone box, apex and two ridge cases as STL with the same positive signed volumes as Manifold. Six native and polyhedron hollow samples were exported through both OpenSCAD and Python OpenSCAD. All volumes matched within relative tolerance 1e-5. Six 3MF archives reopened with mesh data.

Live model probes returned Manifold NoError for the [button assembly](../artifacts/extrusion-review/button.log) with 6,516 triangles and the [numbered die](../artifacts/extrusion-review/dice.log) with 2,116 triangles.

From the workzone root, run the focused workzone suite with

```powershell
.venv/Scripts/python.exe -I -B -m pytest -p no:cacheprovider -q anchorscad-core/tests/extrusion_geometry_test.py
```
