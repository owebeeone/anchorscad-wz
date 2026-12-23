# Manifold4 Renderer — State-AXIS REVIEW

**Review object:** Python OpenSCAD 2.3.0rc1 at `D:/projects/limbo/anchorscad-wz/artifacts/release-2.3.0rc1/remediation-2`, HEAD `3ddc89ecc055c43476873152c48852328184ede7`. Controlling release DRAFT: `dev-docs/Manifold4-Release-DRAFT.md`, supplemented by `dev-docs/Manifold4-Renderer-Remediation-2-DRAFT.md`. HEAD and clean status verified at start and end.

**Baseline:** Original `c51d2289ccffa305f269f8afe27ff565ed904ef1`; immediate predecessor `3a9c913a70cd7217b2425756f7b0990410fd5608`. Sources read directly from the verified clean checkout; changes inspected with Git diff.

**Date:** 2026-12-21.

**Axis:** State semantics, ownership, mutation, failure recovery and dimensional transitions, including the public Surface mandate. Independent, adversarial, read-only. Nothing here relies on the parallel reviewer. Filed verbatim by the lane owner.

**Verdict: GO** — all inherited open findings verified closed. No open P0, P1 or P2 findings. One new P3 shading defect is nonblocking.

---

## Prior-finding closure table

As the replacement State reviewer, I independently reran the original remaining counterexamples.

| ID | Disposition claimed | Verified on corrected tree | Status |
|---|---|---|---|
| P2-12 | Concrete fixed-output skip contexts; static inference for wrappers | Direct disabled Cube, Sphere, Translate, Union, linear extrusion and revolve returned empty usable Manifold contexts. Empty STL export succeeded. Disabled planar Translate returned a CrossSection context. Same-renderer cube recovery succeeded. | Closed |
| P2-13 | Normalize empty operand dimensions without changing position | Reran enabled Union and Translate containing disabled Square, both operand orders, through Hull and Difference followed by extrusion. Hull volumes were 1 in both orders; Difference volumes were 0 for empty-left and 1 for empty-right. | Closed |
| P3-2 | Forward transformed planar Hull DEBUG masks | Original identity DEBUG Square through Hull/extrusion retained alpha 0.5 throughout. Rotated/translated identity variant also passed; mixed normal/DEBUG Hull regression passed. | Closed |

Previously closed roots remain covered by the complete inherited suite, including grouping, transformations, empty propagation, modifiers, recovery, consolidation and insertion ownership.

## Changed-range analysis

The immediate range changes seven files: `m3dapi.py`, two regression files, README, CHANGELOG, the second remediation DRAFT and the staging allowlist. Production changes remain confined to `m3dapi.py`.

The skip checker now uses concrete fixed-output context classes or `_empty_context` for neutral wrappers. That helper inspects node names and children without calling their geometry renderers. A disabled wrapper containing a malformed Polyhedron successfully returned empty output.

All four reducers call `_dimensional_operands`. It selects dimension from meaningful solid/shell geometry and substitutes incompatible empty placeholders without deleting or reordering operands. Independent probes confirmed original contexts, transforms and DEBUG masks remained unchanged across all four reducers. Mixed nonempty dimensions raised an explicit error and traversal state recovered.

Extrusion now constructs unified solid geometry and updates existing alpha properties through an inverse coordinate map. Background remains separate shells. Independent comparison confirmed identical triangle indices, XYZ, normals, RGB and STL triangle payloads between plain and highlighted controls.

Replacing the inherited two-part structural assertion with regional alpha assertions is appropriate: partition count was an implementation detail that conflicted with the required geometric invariance. The replacement retains a concrete mixed-region expectation. However, the new nonuniform-taper/twist tests check only that some highlighted and some opaque vertices exist; they miss P3-3 below.

**New architectural roots: none.** P3-3 is a local inverse-map arithmetic defect at the existing shading boundary, explicitly classified **nonarchitectural**. It does not require redesign.

## 0. Evidence base

Read the complete generated State instructions; cold README, MANIFOLD4 and public signatures before implementation/design inspection; applicable review-loop skill; AGENTS; RELEASE; original and both remediation DRAFTs; prior State report; and merged remediation plans 1 and 2.

Inspected relevant `base.py` dispatch/child mutation and `modifier.py` behavior; context ownership and traversal in `m3dapi.py:340–860`; changed reducers around `1114–1159`; extrusion and Hull around `1324–1528`; viewer conversion in `viewer/model.py:17–87`; both remediation test files; fixture, package metadata and changed-range diff.

Runtime probes used the permitted interpreter with `-B -I -`. Verified Python **3.10.16**, Manifold **4.0.0**, and imports resolving into this frozen checkout.

Exactly one headless suite ran:

```powershell
$env:PYTHONDONTWRITEBYTECODE='1'
./.venv/Scripts/python.exe -B -m pytest -p no:cacheprovider -q tests --basetemp D:/projects/limbo/anchorscad-wz/artifacts/review-state-r2/pytest
```

Result: **230 passed, 1 GUI test deselected**, one existing PyOpenGL configuration warning, in 3.64 seconds. This includes the historical gallery/export coverage and inherited regressions.

Independent inline probes exercised original remaining counterexamples, typed empty placeholders, ownership, mixed-dimensional failure, malformed input suppression/recovery, alpha classification and viewer data isolation.

The README sphere-minus-colored-cubes walkthrough wrote SCAD and STL into an automatically cleaned external `TemporaryDirectory`; resulting volume was `3759.553832775124`.

No builds, dependency changes, GUI launch, candidate writes or Git mutations occurred.

## Problem, requirement provenance, and scope

The user requires working Manifold 4 model generation and release preparation, with the historical primitive gallery and a renderer review loop. Existing booleans, transforms, dimensional transitions, modifiers and export are covered by the controlling release contract. The focused gate requires closure verification and examination of changed shared boundaries.

The supported route is demonstrably feasible: first-use modeling/export and the full headless suite pass. No backend replacement, infrastructure prerequisite, additional external verifier or advanced modeling wrapper is necessary.

The changes address adapter-owned failures using existing context, reducer and extrusion boundaries. Source corrections, regression tests, release documentation and staging inclusion are authorized release work. Installed dependencies are reference-only; legacy/live experiments, Qt/Metal, unrelated viewer work and publication remain excluded.

P3-3 affects existing DEBUG intent but neither solid correctness nor export. It warrants a localized follow-up, not an added release prerequisite. No material authority gap or unsupported prerequisite was found.

## 1. Findings

### [P3-3] Twisted extrusion reverses nonuniform taper in the wrong order

**Classification:** New, bounded, nonarchitectural shading defect.

**Location:** `src/pythonopenscad/m3dapi.py:1422–1430`, `_linear_extrude.source_point`; coverage gap in `tests/renderer_final_round_test.py:84–104`.

**Invariant and responsible component:** The adapter’s inverse extrusion map must recover the source profile point before testing DEBUG membership. A wholly DEBUG profile has no normal region that should become opaque.

**Reproduction:**

```python
import pythonopenscad as p
from pythonopenscad.m3dapi import M3dRenderer

model = (
    p.Square([2, 1]).translate([2, 3, 0])
    .add_modifier(p.DEBUG)
    .linear_extrude(
        height=3, twist=90, slices=3, scale=[0.5, 1.2]
    )
)
data = model.renderObj(M3dRenderer()).get_solid_manifold().to_mesh().vert_properties
```

Observed alpha counts: **12 vertices at 0.5; 30 at 1.0**. Every vertex should retain DEBUG alpha.

For output position approximately `[1.5, -4.8, 3]`, the current inverse returns approximately `[9.6, 1.25]`, outside the profile. Undoing componentwise taper before inverse rotation returns `[4, 3]`, on the original DEBUG boundary.

**Root cause:** The callback applies inverse rotation and then componentwise inverse scale. These operations do not commute for nonuniform scale; the observed backend transformation requires inverse scale first.

**Impact:** Fully highlighted twisted/tapered profiles acquire opaque regions. Uniform taper and untwisted controls passed. Independent checks confirmed unchanged geometry, normals, RGB and STL output, supporting P3 severity consistently with the inherited shading-only P3-2.

**Required correction:** Reverse the transformation order in the inverse callback while retaining collapsed-apex handling and property-copy ownership.

**Closure test:** Require all alpha values to equal 0.5 for the reproduction, including twist 90/180 and nonuniform taper. Add a mixed-region case with independently computed expected source membership. Preserve exact geometry, normals, RGB and export comparisons.

This is not authorized boundary interpolation: the reproduction has no normal/DEBUG seam.

## 2. Invariant analysis

The principal attacks held:

- **Skip safety:** Disabled malformed geometry was not evaluated; concrete empty output remained extractable/exportable.
- **Positional semantics:** Empty-left subtraction stayed empty; normalization preserved operand ordering and originals.
- **Recovery:** Mixed-dimensional composition and malformed SHOW_ONLY geometry left depth zero and suppression false; subsequent cube rendering succeeded.
- **Geometry/property isolation:** Highlighting preserved triangle indices, positions, normals, RGB and STL triangle payloads exactly in independent controls.
- **Viewer ownership:** Mutating converted viewer data left source manifold properties unchanged.
- **Metadata propagation:** Original Hull cases and transformed/mixed-region regressions passed; P3-3 identifies a separate inverse-map limitation.
- **Regression continuity:** All 230 headless tests passed, including inherited ownership and historical gallery/export checks.

No concurrency or persistence guarantee was assumed.

## 3. Risks and next action

This review did not rebuild distributions, repeat installed-wheel validation on Python 3.12, launch a viewer or establish cross-platform behavior. Documented float32 precision and optional API gaps remain limitations.

**Next action:** The lane owner may accept this tuple subject to the independent parallel verdict, recording P3-3 as a nonblocking localized follow-up. This GO does not authorize publication, tags or pushes.
