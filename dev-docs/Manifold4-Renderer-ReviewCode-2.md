# Manifold4 Renderer — Code-AXIS REVIEW

**Review object:** Python OpenSCAD 2.3.0rc1 at `D:/projects/limbo/anchorscad-wz/artifacts/release-2.3.0rc1/remediation-2`, frozen HEAD `3ddc89ecc055c43476873152c48852328184ede7`. Original and both remediation DRAFTs read. HEAD matched and status was clean at start and end.

**Baseline:** Original source `c51d2289ccffa305f269f8afe27ff565ed904ef1`; immediately preceding checkpoint `3a9c913a70cd7217b2425756f7b0990410fd5608`. Sources read from the frozen checkout; changes inspected using `git diff`.

**Date:** 2026-12-21

**Axis:** Code: focused closure, changed call graphs, dimensional compatibility, extrusion geometry, mesh properties and export. Independent, adversarial, read-only. The other axis runs in parallel; nothing here relies on its current-round report. Filed verbatim by the lane owner.

**Verdict: GO** — all three inherited open P2 findings are closed. No new finding identified within this focused gate.

---

## Prior-finding closure table

As the replacement Code reviewer, I independently reran each original remaining counterexample rather than accepting implementer closure claims.

| ID | Disposition claimed | Verified on corrected tree | Status |
|---|---|---|---|
| P2-8 | N2: normalize empty operand dimensions without removing operands | Original enabled Union and Translate around disabled squares now work in both positions. Hull volumes are 1/1; Difference volumes are 0/1. Union gives 1/1 and Intersection 0/0. Nested transformed permutations pass in the suite. | Closed |
| P2-11 | N1: concrete fixed-output checks and constructible inferred empty contexts | Original directly disabled Cube, Union and linear extrusion return empty Manifolds. Each exports an 84-byte empty binary STL; subsequent cube rendering with the same renderer gives volume 1, depth 0 and suppression false. | Closed |
| P2-12 | N3: construct unified extrusion geometry once and assign alpha afterward | Exact overlapping-square, height-3, twist-90, slices-3 reproduction gives plain/highlighted volume `16.203885181789904`; both directional differences are zero. Triangle indices, positions, normals and RGB match exactly; alpha contains 0.5 and 1. | Closed |

Previously closed roots remain covered by the full inherited regression suite. No inherited test case was removed; the changed DEBUG assertion is assessed below.

## Changed-range analysis

The range `3a9c913a70cd7217b2425756f7b0990410fd5608..3ddc89ecc055c43476873152c48852328184ede7` changes seven files: `m3dapi.py`, two test files, README, changelog, the second remediation DRAFT and the stager’s test allowlist.

Production changes stay inside existing renderer boundaries:

- `RenderStateCheck` delegates dynamic skipped-output selection to `_empty_context`; fixed-output 3D nodes use `RenderStateCheckManifold`.
- Union, Difference, Intersection and Hull call `_dimensional_operands`, which selects a backend from nonempty geometry and replaces incompatible empty placeholders without changing operand order.
- Linear and rotational extrusion supply inverse-coordinate callbacks to `_extrude_planar`. That helper builds the unified solid once, then changes existing vertex alpha.
- Planar Hull forwards transformed DEBUG masks clipped to its result.

These changes alter the private call graph and justify fresh review. They introduce no public signature, context-field, persistent-state or ownership-contract change.

The inherited DEBUG test formerly required separate solid partitions. Its replacement checks alpha on spatially distinct highlighted and ordinary regions. This is appropriate: partition count was an implementation detail that encouraged the geometry-changing construction behind P2-12. The revised assertion preserves regional shading intent, while the new tests separately compare geometry and STL triangles.

**New-root classification:** No new architectural or nonarchitectural adapter root was established. The corrected inherited roots remain bounded, nonarchitectural corrections. No redesign decision is triggered by this review.

## 0. Evidence base

Read the complete generated review instructions, applicable review-loop skill, `AGENTS.md`, `RELEASE.md`, original release DRAFT, both remediation DRAFTs, prior Code report, merged remediation plans 1 and 2, and `MANIFOLD4.md`.

Inspected the complete production delta and its supporting test/documentation changes, particularly:

- `m3dapi.py:695–799`: skip dispatch, static inference and operand normalization.
- Context transform, consolidation and Boolean methods at approximately lines 339–657.
- Reducers at lines 1114–1161 and Hull at lines 1508–1527.
- Extrusion construction and callbacks at lines 1339–1471.
- Relevant public dispatch in `base.py`, modifier contracts in `modifier.py`, and viewer property conversion in `viewer/model.py:60–89`.
- Complete `renderer_final_round_test.py`, relevant inherited remediation tests, and the changed DEBUG assertion.

Runtime inspection established Python **3.10.16**, manifold3d **4.0.0**, and imports resolving into this candidate’s `src/pythonopenscad`.

Ran the permitted headless suite exactly once:

```powershell
$env:PYTHONDONTWRITEBYTECODE='1'
& './.venv/Scripts/python.exe' -B -m pytest -p no:cacheprovider -q tests --basetemp D:/projects/limbo/anchorscad-wz/artifacts/review-code-r2/pytest
```

Result: **230 passed, 1 deselected**, in 3.87 seconds. The existing PyOpenGL configuration warning appeared; no GUI test ran.

Additional read-only `-B -I -` probes independently exercised the original counterexamples, unsupported/invalid disabled geometry, explicit empty backend objects, input ownership, mixed-dimension rejection, inverse alpha classification, centered twisted extrusion, collapsed/nonuniform tapers and signed partial revolves. STL probes used `io.BytesIO`.

At both review boundaries:

```text
HEAD: 3ddc89ecc055c43476873152c48852328184ede7
git status --porcelain --untracked-files=all: <no output>
```

No candidate files, dependencies or Git state were changed. No builds or GUI launches occurred.

## Problem, requirement provenance, and scope

The original directive requires working Manifold 4 model generation and release readiness, followed by an adversarial renderer review. The inherited failures directly contradicted existing adapter contracts: disabled geometry caused crashes or dimensional incompatibility, and DEBUG highlighting altered exported solid geometry.

The responsible components are the adapter’s skip dispatcher, dimensional reducers and extrusion helper. Their local corrections address demonstrated failures through the existing supported backend. The passing suite and independent geometry probes establish that this route remains feasible; no dependency replacement, external verifier or infrastructure change is necessary.

The final focused gate authorizes closure verification and examination of changed helper boundaries. Source, tests, scoped documentation and test staging changes support those corrections. No unrelated implementation expansion was identified. Legacy source, live experiments, Gearu/GWZ and the installed backend remained reference-only.

Qt/Metal, unrelated viewer UI, optional modeling operators and publication remain outside this verdict. Fresh distribution builds and the Python/platform installation matrix were not independently regenerated because this read-only review prohibits them.

## 2. Invariant analysis

**Disabled geometry is not evaluated.** Static inference inspects node specifications and children. A disabled Translate around an invalid polyhedron returns empty successfully. Disabled Surface and Minkowski roots also return empty without invoking their unimplemented backend operations.

**Empty normalization preserves subtraction position and ownership.** Beyond the public counterexamples, explicit empty Manifold/CrossSection objects were combined with opposite-dimension live contexts through all four reducers, in both orders. Output types followed live geometry; source transforms and solid tuples stayed unchanged. Four public reducers continued rejecting genuinely nonempty planar/spatial mixtures.

**Highlighting preserves geometry and non-alpha properties.** The original reproduction has identical mesh triangles and all property columns preceding alpha. Additional centered extrusions with twists −90/180, zero or one-axis collapse, nonuniform taper and explicit RGBA retained identical positions, normals, RGB and topology. An independent inverse-map check classified alpha correctly for all 88 vertices of a twisted, anisotropically tapered example.

**Revolve and background semantics hold.** Positive and negative 270° partial-revolve probes retained identical geometry and non-alpha properties. Suite checks cover signed 90° revolves, separate background shells and exclusion from solid output. Hull highlight regressions retain regional alpha rather than tinting every vertex.

One aggressive collapsed-axis probe produced a small negative subtraction volume despite identical meshes. The plain solid subtracted from itself reproduced exactly the same `-0.0008960580381389318` result. This therefore does not demonstrate a DEBUG-induced geometry change or a newly introduced adapter root.

**Inherited behavior remains covered.** The full suite retains grouping, transforms, resize, zero taper, empty propagation, named colors, traversal recovery, consolidation/insertion ownership, mesh layout, historical gallery and export regressions.

## 3. Risks and next action

Documented highlight interpolation, boundary tolerance and conservative collapsed-apex alpha remain accepted policies. The collapsed-axis self-subtraction observation is a residual backend numerical limitation; it does not distinguish highlighted from ordinary geometry.

The next action is lane-owner reconciliation with the independent peer verdict and existing release-artifact evidence. This Code GO applies only to the exact frozen tuple and does not authorize publication.
