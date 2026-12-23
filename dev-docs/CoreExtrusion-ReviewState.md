# Core extrusion — STATE-AXIS REVIEW

**Review object:** Production extrusion, `dev-docs/CoreExtrusion-DRAFT.md`, frozen and clean.  
**Baseline:** Core `fa3f92e47ce90bda4886a673ca6538f1e0c3fb0a`, unchanged at start and end. DRAFT read with `git show HEAD:`, source from clean checkout.  
**Date:** 2026-12-22  
**Axis:** Geometry state, reuse and failure handling. Independent, adversarial, read-only. The other axis runs in parallel. Nothing here relies on it. Filed verbatim by the lane owner.

**Verdict: NO-GO** — seven P2 findings block.

---

## 0. Evidence base

Inspected `src/anchorscad/extrude.py` ranges cited below, 2444–2594, 2662–2736, 3155–3294, 3691–3765, `extrude_flex.py` 30–108, 228–287, `tests/extrude_clean_test.py` 1–107 and plane test inventory. Workzone Python `-I -B` probes verified snapshot module paths and Manifold 4.0.0.

## Problem, requirement provenance, and scope

The DRAFT quotes the operator requesting regression coverage before fixes. Probes below demonstrate failures against existing interfaces. Local Core remedies suffice. Dependencies are reference-only. No infrastructure changes, fixes or publication authorized here.

## 1. Findings

### [P2-1] Closure comparison cancels coordinates

`extrude.py:723` sums signed differences. Cleaning `(0,0),(4,0),(4,4),(-1,1)` drops the last corner, reducing area 12 to 8. Compare distance instead. Assert four vertices and area under cyclic reorder.

### [P2-2] Cleanup cache ignores tolerance

`745–758`: Reuse `MappedPolygon` on `(0,0),(2,.001),(4,0),(4,4),(0,4)`. Tolerances `1e-7,.1` yield counts `5,5`, reversed `4,4`. Key by tolerance or recompute. Compare both orders against fresh instances.

### [P2-3] Identity transformation resets path state

`1095–1111`: Reversed rectangle `[-2,4]×[0,4]` with `trim_negx=True` changes minimum X from 0 to −2 and loses reversal after `transform()`. Preserve modifier and reversal. Assert identical cleaned geometry and winding.

### [P2-4] Reverse leaves metadata forward

`955–966`: Reversed 4-square starting at origin returns `(0,4)` first but `polygon_with_maps()` associates `(0,0)`. Reverse corresponding metadata too. Assert point/operation alignment throughout.

### [P2-5] Explicit direction replaced by endpoint

`1916–1920,1495–1497`: `(5,5)→(9,5)` with override `(4,0)` and ten segments first samples `(.9,.5)` instead of `(5.4,5)`. Convert supplied vector. Assert translated samples and endpoint continuity.

### [P2-6] Manifold offset keyword obsolete

`1032`, `extrude_flex.py:81`: Square offset +1 and flex offset −.6 raise `TypeError` for `circular_segments`. Use supported `quality` argument. Assert expanded and contracted bounds.

### [P2-7] Multiple contours bypass modifiers

`1002–1005`: Two 2-squares at X −5 and 3 retain both despite `trim_negx=True`. Apply modifiers across contours or explicitly reject unsupported combinations. Assert only positive square survives.

## 2. Invariant analysis

Construction exception rollback correctly cleared names and stack. Single-contour trimming worked before transformation.

## 3. Risks and next action

Flex selects only `polys[0]` after offset. Once P2-6 is addressed, test disconnected results. Next, encode counterexamples against the frozen baseline.
