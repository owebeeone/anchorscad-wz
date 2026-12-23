# Core extrusion — STATE-AXIS REVIEW

**Review object:** Round 1, `dev-docs/CoreExtrusion-DRAFT.md`, amended, frozen and clean.  
**Baseline:** `fa3f92e47ce90bda4886a673ca6538f1e0c3fb0a` → `d6f2e85231abea18bdadf5c1d4716d8a4aac3173`, clean checkout and `git diff HEAD^ HEAD`.  
**Date:** 2026-12-22  
**Axis:** Geometry state, reuse and failure handling. Independent, adversarial, read-only. The other axis runs in parallel. Nothing here relies on it. Filed verbatim by the lane owner.

**Verdict: NO-GO** — four P2 findings block. I pre-commit to GO on a revision resolving P2-1 through P2-4 as specified.

## Prior-finding closure table

| ID | Disposition claimed | Verified on corrected tree | Status |
|---|---|---|---|
| S1 | Distance closure | Four rotations retain area 12 | Closed |
| S2 | Tolerance-keyed cache | Both orders match fresh counts 5/4 | Closed |
| S3 | Preserve transform state | Identity retains reversal and clipped area 16 | Closed |
| S4 | Reverse metadata | All square points match both traversals | Closed |
| S5 | Direction override | Ten translated segments match linspace | Closed |
| S6 | Offset dispatch | Square +1 and flex −.6 bounds correct | Closed |
| S7 | Complete clipping | Only positive square remains | Closed |

## Changed-range analysis

Shared ring preparation, signed component sweeps, cut emptiness, offset dispatch, transformation and regression changes match the plan. Segment-count and tangent changes support sampling. Four additional pre-existing, **nonarchitectural** roots below affect the same geometry contracts.

## 0. Evidence base

Read DRAFT, prior State report, merged plan, production diff, `extrude.py` 690–758, 949–1119, 1463–1549, 1706–1821, 2183–2215, 2675–2759, 3179–3349, 3700–3758 and geometry suite. Workzone Python `-I -B` confirmed snapshot imports. Cache-disabled pytest passed 97/97 including original probes and four islands. Additional in-memory probes used suite helpers. HEAD and clean status verified twice.

## Problem, requirement provenance, and scope

The amended operator directive authorizes Core extrusion fixes and regression tests. DRAFT requires actual transformed material and valid solids. Existing native and polyhedron routes demonstrate local corrections are feasible. Dependencies remain reference-only. No added prerequisite.

## 1. Findings

### [P2-1] Reflection retains arc direction

`extrude.py:1814–1821`. Build `move((2,0)).arc_centre_sweep((0,0),90).line((0,0)).build()`. Reflect with `transform(ad.scale([-1,1,1]))`. Native linear `h=1,fn=32` volume changes 3.140331→9.390750. The quarter-circle becomes three quarters. Flip direction for orientation-reversing planar transformations. Assert mirrored samples and unchanged volume.

### [P2-2] Identity drops arc resolution

Same `_ArcTo.transform` omits `meta_data`. Give that arc `metadata=ad.EMPTY_ATTRS.with_fn(4)`. Identity changes sample count 6→34 with `ATTRS`, volume 3.061467→3.140331. Preserve per-operation metadata. Assert identical samples and volume.

### [P2-3] Cutter bounds truncate native twists

`extrude.py:3204–3231`. Native square `(2,0)…(6,4)`, first edge named `side`, `h=4,twist=90,slices=1`. Adding only `surface_args('side',post=ad.tranZ(100))` changes maximum X 7.071068→6 and volume 51.151948→50.219707. Endpoint layers underestimate intermediate extrema. Use conservative bounds enclosing native tessellation. Assert distant-plane invariance also at four slices.

### [P2-4] Collapsed layers retain degenerate faces

`extrude.py:2685–2699,3289–3303`. `profile(square(-2,-2,4))`, linear `h=2`, scales `(0,0)` and `(0,1)` produce native volumes 32/3 and 16. Both polyhedra raise `ManifoldError: Not manifold`. Merge coincident terminal vertices and omit collapsed faces. Assert both volumes and valid mesh status.

## 2. Invariant analysis

Nested islands, signed rotations, erased offsets, flex cache recovery and disconnected clipping survived.

## 3. Risks and next action

Add these four counterexamples before consolidated second-round correction.
