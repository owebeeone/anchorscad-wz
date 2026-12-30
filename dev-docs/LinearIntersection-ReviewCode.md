# LinearIntersection — CODE-AXIS REVIEW

**Review object:** Linear `79ae160f71aa1f0a36f6ca428f22ae922c34b7de`, LinearIntersection-DRAFT.md, clean at both checks  
**Baseline:** `14da495365743fe89c0a344841205336a65d4bc8` via git show and diff  
**Date:** 2026-12-30  
**Axis:** Interfaces, compatibility and correctness. Independent, adversarial, read-only. Filed verbatim by the lane owner.

**Verdict: NO-GO** — One P2. I pre-commit to GO on a revision resolving P2-1 as specified.

## 0. Evidence base

Read README first, DRAFT, linear.py:347–395,1205–1350, intersections_test.py:1–106 and Core polyhedron_from_planes.py:237–248. Pytest passed 93 tests. Ran baseline and shear probes in memory.

## Problem, requirement provenance, and scope

DRAFT records user authorization for direct intersections correcting lost offsets and scaled line directions while preserving oriented frames. Linear-only edits fit scope. Core remains reference-only. No dependency changes needed.

## 1. Findings

### [P2-1] Normalizing before crossing creates false intersections

`linear.py:1228–1233` loses cancellation accuracy under shear. Set `v=(1,2,3)`, with X,Y,Z standard axes. Build A at zero with columns `(v,7636*v+Y,Z)`, B at Z with `(X,Y,v)`, C at Z with `(v,Y,Z)`. Both `plane_line_intersect(A,B)` and `plane_intersect(A,C)` must return `None` by README. Both instead return origins beyond `1e11`. A spans exactly the same directions as C. Use power-of-two rescaling and cancellation-resistant cross products. Regress both calls and retain scale tests.

## 2. Invariant analysis

Nine rigid/reflected comparisons matched baseline orientation and origins to rounding. Tests verified handedness, incidence and input ownership. Signatures remain compatible.

## 3. Risks and next action

Consumers can accept spurious distant vertices. Correct `_plane_axes` and rerun probes.
