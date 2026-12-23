# Core extrusion — STATE-AXIS REVIEW

**Review object:** Round 2, `dev-docs/CoreExtrusion-DRAFT.md`, amended, frozen and clean at `510fe4485fea254af2a48d9df986d0b3cfa2b686`.  
**Baseline:** `fa3f92e47ce90bda4886a673ca6538f1e0c3fb0a` → `d6f2e85231abea18bdadf5c1d4716d8a4aac3173` → reviewed HEAD. Read checkout and `git diff HEAD^ HEAD`.  
**Date:** 2026-12-22  
**Axis:** Geometry state, transformation, failure handling and serialization. Independent, adversarial, read-only. The other axis runs in parallel. Nothing here relies on it. Filed verbatim by the lane owner.

**Verdict: GO** — no open P0/P1/P2. One nonblocking P3.

## Prior-finding closure table

| ID | Disposition claimed | Verified on corrected tree | Status |
|---|---|---|---|
| P2-1 | Reverse reflected arc direction | Mirrored quarter-circle samples and unchanged volume | Closed |
| P2-2 | Preserve arc metadata | Identity retains `fn=4` samples and volume | Closed |
| P2-3 | Conservative twist bounds | Distant cut preserves square bounds and volume at one and four slices | Closed |
| P2-4 | Weld collapsed tips | Apex and ridge produce valid solids of volumes 32/3 and 16 | Closed |

## Changed-range analysis

Shared sampling now covers implicit closing edges. Arc transformations retain resolution and account for orientation. Cutter bounds use effective renderer settings and enclose intermediate twists. Terminal rank selects ridge/apex welding. The SCAD-only face reversal uses a shallow copy with replacement faces, preserving internal winding. All changes follow the dispositions, including the owner’s serialization supplement. P3-1 is a bounded numerical issue. No new architectural root.

## 0. Evidence base

Read DRAFT, State-1, RemPlan-2, production and test diff, `extrude.py` 2630–2787 and 3320–3411, geometry tests 1–115, 141–162 and 338–424. Confirmed snapshot import with workzone Python `-I -B`. Cache-disabled pytest passed **118/118**. Separately reran original State cases via test functions and probed concave profiles, twist/taper combinations, ridge subdivisions, serialized coordinates and resulting mesh triangles. HEAD and clean status verified twice.

## Problem, requirement provenance, and scope

The amended operator directive authorizes Core extrusion corrections and regression tests. Material, transformed profile, valid topology and winding were demonstrably affected. Local corrections use existing native and polyhedron routes. No dependency changes or additional prerequisites are necessary. External CLI verification remains with the owner.

## 1. Findings

### [P3-1] Exact comparison leaves numerical slivers on serialized ridges

`src/anchorscad/extrude.py:2722–2743`. `_close_collapsed_layer` uses exact `np.unique` on projected coordinates. Render `LinearExtrude(path=profile(square(-2,-2,4)), h=2, scale=(0,1), fn=3, use_polyhedrons=True)` and inspect SCAD points at Z=2. Six ridge vertices represent four intended positions. Adjacent Y values `-0.6666666666666669` and `-0.6666666666666665` produce near-zero-area triangles. Manifold returned volume 16 and zero degenerate output triangles, so no demonstrated material loss. Cluster projected values within scale-aware roundoff before remapping. Assert four ridge positions and no numerical slivers for this case while retaining distinct asymmetric subdivisions.

## 2. Invariant analysis

Four clipped islands survived both sweep types and backends. Existing winding, hole, cache and state-reuse tests passed. Repeated SCAD serialization around direct Manifold rendering retained identical text and correct opposing signed-volume conventions. Additional asymmetric and concave ridge probes retained expected untwisted volumes.

## 3. Risks and next action

Record P3-1 as a follow-up and proceed to the owner’s combined gate decision.
