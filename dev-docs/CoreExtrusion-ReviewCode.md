# Core extrusion — CODE-AXIS REVIEW

**Review object:** Production extrusion, `dev-docs/CoreExtrusion-DRAFT.md`, frozen baseline  
**Baseline:** Core `fa3f92e47ce90bda4886a673ca6538f1e0c3fb0a`, read from clean checkout and `git show HEAD`  
**Date:** 2026-12-22  
**Axis:** Architecture, interfaces, call graphs and compatibility. Independent, adversarial, read-only. The other axis runs in parallel. Nothing here relies on it. Filed verbatim by the lane owner.

**Verdict: NO-GO** — Seven P2 findings block.

---

## 0. Evidence base

HEAD matched and porcelain status was empty before and after. Read DRAFT, `extrude.py` lines 972–1066, 2635–2734, 3155–3294, 3683–3763, `extrude_flex.py` 53–103 and 441–493, `renderer.py` 889–930, `tests/extrude_ph_test.py` and plane test coverage. Isolated in-memory Python probes verified snapshot imports and exercised `render(shape.solid('s').at()).build_mesh()` through workzone Python OpenSCAD and Manifold 4.0.0.

## Problem, requirement provenance, and scope

The operator requested regression evidence before fixes. DRAFT requires material, orientation, clipping and backend parity. All failures below arise in Core’s existing routes. Local corrections suffice. Dependencies are reference-only. No infrastructure changes required.

## 1. Findings

Use unclosed A=`[(1,0),(1,4),(5,4),(5,0)]`, B=`[(2,1),(4,1),(4,3),(2,3)]`, height 1, rotation fn=16. Reverse both for counterclockwise exterior.

### [P2-1] Obsolete offset argument

`extrude.py:1032–1036`, `extrude_flex.py:85,103`. Single-contour offset raises TypeError on `circular_segments`. Manifold accepts `quality=8`. Update calls and test positive and negative offsets across both modules.

### [P2-2] Multiple paths bypass modifiers

`extrude.py:1004–1005`. A+B with offset +1 still yields native volume 12. Apply modifiers to the complete section before returning. Assert exterior expansion and hole contraction.

### [P2-3] Inverted polyhedra

`extrude.py:2701–2709,3287,3752`. A yields signed volumes −16 and −293.900877 despite `NoError`. Normalize exterior winding relative to sweep direction. Test both windings against positive native volumes.

### [P2-4] Closure index exceeds layer

`extrude.py:2642–2647`. A+B repeats index zero, mapped to four in a four-point layer. Linear mesh accesses index 8 of 8. Remap unique vertices and canonicalize closure. Test implicit and explicit closure across both sweeps.

### [P2-5] Native rotation misreads ranges

`extrude.py:3692–3700`. A+B concatenates coordinates with index ranges, raising ValueError. Pass points and paths separately. Assert hollow revolution volume 220.425657.

### [P2-6] Independent solids fill voids

`extrude.py:2720–2733,3753–3762`. Explicitly close reversed A+B after reversing both contours. Polyhedron rotation returns 293.900877, losing the cavity. Preserve nesting through subtraction or shared topology. Assert 220.425657 and test disconnected islands.

### [P2-7] Empty cutter is an open triangle

`extrude.py:3222–3239`. CCW rectangle starting `(1,0)→(5,0)` named `side`, `surface_args('side',post=tranZ(-10))` raises `Not manifold` in both modes. Represent empty intersection validly. Test −10, −2, +2 for volumes 0, 8, 16.

## 2. Invariant analysis

Reversed A matched native volumes and bounds at ±90° and ±360°. Axis-touching rotation and simple flexible extrusion passed.

## 3. Risks and next action

Add failing mesh regressions before remediation. Existing polyhedron examples lack signed-volume assertions.
