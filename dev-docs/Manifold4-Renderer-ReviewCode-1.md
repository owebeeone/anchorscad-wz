# Manifold4 Renderer — Code-AXIS REVIEW

**Review object:** Python OpenSCAD 2.3.0rc1 at `D:/projects/limbo/anchorscad-wz/artifacts/release-2.3.0rc1/remediation-1`, frozen HEAD `3a9c913a70cd7217b2425756f7b0990410fd5608`. Both controlling DRAFTs were read. HEAD matched and Git status was clean at both review boundaries.

**Baseline:** Original source `c51d2289ccffa305f269f8afe27ff565ed904ef1`; previous reviewed candidate `de970973ffe707e4c5c811dc93a4e1f21bba4275`. Sources were read from the frozen checkout and changes inspected with `git diff`.

**Date:** 2026-12-21

**Axis:** Code: architecture, public dispatch, geometry semantics, dimensional compatibility, Manifold 4 calls, mesh properties and export. Independent, adversarial, read-only. Nothing here relies on the current-round peer report. Filed verbatim by the lane owner.

**Verdict: NO-GO** — three P2 findings block: incomplete closure of P2-8 and two newly discovered bounded defects, P2-11 and P2-12. I pre-commit to GO on a revision resolving these findings as specified, provided the inherited regression checks remain passing and changed boundaries introduce no further defect.

---

## Prior-finding closure table

This fresh replacement reviewer independently reran the original Code counterexamples on the corrected tree, satisfying originating-closure duties. Passing original examples are distinguished from complete closure of their underlying invariant.

| ID | Disposition claimed | Verified on corrected tree | Status |
|---|---|---|---|
| P2-1 | M1: union each intersection operand first | Original disjoint-cube union intersected with containing box gives volume 2; planar equivalent gives area 2. Reordered/transformed cases and distributive checks passed. | Closed |
| P2-2 | M2: remove tuple-wrapped reductions | Exact direct multi-child projection, offset and fill yield extruded volumes 2, 18 and 2. Cut projection gives area 2. | Closed |
| P2-3 | M3: correct Euler component mapping | Original X rotation gives bounds `(0,-4,0,2,0,3)`; Y rotation gives `(0,0,-2,4,3,0)`. Independent mixed-angle vertex regression passed. | Closed |
| P2-4 | M4: scalar rotation defaults to Z | Original rotated rectangle extrusion has volume 2 and bounds `(-1,0,0,0,2,1)`; explicit-Z comparison passed. | Closed |
| P2-5 | M5: planar transformed bounds | Original planar resize extrusion gives volume 8. Translated, rotated, two-component and auto cases passed; 3D resize control passed. | Closed |
| P2-6 | M6: normalize negative-X profiles | Original positive and negative full revolves both give volume `15.607225761290259`. Partial negative revolve placement and crossing-axis rejection passed. | Closed |
| P2-7 | M7: preserve planar modifier state | Original direct DEBUG/BACKGROUND squares render without exceptions. Extrusion gives DEBUG solid volume 1 or BACKGROUND shell volume 1 with empty solid output. Transformed/grouped regressions passed. New geometry-changing behavior is separately recorded as P2-12. | Closed for original root |
| P2-8 | M8: disabled wrappers must not impose 3D dimensionality | Exact disabled translated-square union now gives extrusion volume 1. Wrapper permutations pass. Nested all-disabled wrappers still impose an incompatible dimension on Hull/Difference; reproduction below. | **Incomplete; open** |
| P2-9 | M9: default extrusion scale only on `None` | Original scalar zero and vector zero both give pyramid volume 4; omitted scale gives prism volume 12. Apex checks passed. | Closed |
| P2-10 | M10: typed empty reductions | All five original disabled-input forms complete with appropriate empty geometry. Their no-child forms and background-only projection also pass. | Closed for enumerated consumers |
| P3-1 | M11: normalize named RGB/RGBA | Original `"transparent"` cube renders with alpha 0; explicit override gives alpha 0.7. | Closed |

## Changed-range analysis

The range `de970973ffe707e4c5c811dc93a4e1f21bba4275..3a9c913a70cd7217b2425756f7b0990410fd5608` changes seven files: adapter implementation, the Color docstring, README, changelog, remediation DRAFT, regression tests and the stager’s test inclusion list.

Production changes introduce planar debug-region metadata, replace-based context transformations, different Boolean grouping, revised dimensional inference, shared extrusion handling and scoped traversal state. The documentation and stager changes support these dispositions; no unrelated production expansion was identified.

The following classifications apply:

- **P2-8:** continuing bounded dimensional-inference defect from the original finding; not a new architectural root.
- **P2-11:** newly discovered **nonarchitectural** constructor/checker-selection defect. The neutral skip branch calls a constructor that cannot accept arguments.
- **P2-12:** newly discovered **nonarchitectural** extrusion algorithm defect. Independently extruding shading partitions changes finite-slice geometry. Correction belongs at the existing planar extrusion boundary; no new public interface or external infrastructure is required.

**No new architectural root cause is identified in this report.** This verdict applies only to the exact frozen tuple and stated scope.

## 0. Evidence base

Read or inspected:

- Complete generated Code review prompt, applicable review-loop instructions, `AGENTS.md` and `RELEASE.md`.
- Original release DRAFT and amended remediation DRAFT.
- Original Code report, merged remediation plan and program checkpoint.
- Adapter contexts, transform construction, state traversal, primitive/mesh construction, Boolean reducers, polygon/text paths, fill, projection, hull, offset, extrusion and color dispatch in `src/pythonopenscad/m3dapi.py`.
- Relevant public argument definitions and dispatch in `base.py`; modifier definitions and public exports.
- `viewer/model.py:60–89`, where backend properties become viewer data.
- `MANIFOLD4.md`, relevant README/changelog claims, remediation regressions, and baseline/remediation implementation diffs.

Runtime inspection established Python **3.10.16**, manifold3d **4.0.0**, and imports resolving into this frozen candidate’s `src/pythonopenscad`.

Ran the permitted headless suite once:

```powershell
$env:PYTHONDONTWRITEBYTECODE='1'
& './.venv/Scripts/python.exe' -B -m pytest -p no:cacheprovider -q tests --basetemp D:/projects/limbo/anchorscad-wz/artifacts/review-code-r1/pytest
```

Result: **159 passed, 1 deselected**, in 2.61 seconds. The existing PyOpenGL configuration warning remained; no GUI test ran.

Additional read-only inline probes used the candidate interpreter with `-B -I -`. They independently exercised original counterexamples, direct disabled roots, nested empty wrappers, debug-versus-normal twisted extrusion, polygon holes, tilted pentagonal-prism triangulation and in-memory STL conversion.

At start and end:

```text
git rev-parse HEAD
3a9c913a70cd7217b2425756f7b0990410fd5608

git status --porcelain --untracked-files=all
<no output>
```

No files, dependencies or Git state were changed. No GUI was launched. Export probes used `io.BytesIO`.

## Problem, requirement provenance, and scope

The user requested actual Manifold 4 model generation and release preparation, then explicitly requested a review of the entire existing renderer because of suspected correctness holes. The controlling documents include transforms, CSG, planar operations, extrusion, modifiers, properties and export.

The remaining blockers are concrete failures owned by the adapter:

- A wholly planar tree becomes incompatible because an empty wrapper contributes a fabricated 3D type.
- Disabling a root model crashes before returning an empty result.
- A highlighting modifier changes exported solid geometry.

These violate existing dimensional, modifier and model-generation contracts. They do not require additional backend operations, a new dependency, a new viewer or independent verification by another component.

The supported Manifold 4 route is feasible: the headless suite and independent geometry controls pass. Local corrections within context selection, skip handling and extrusion processing are appropriate. No dependency or infrastructure replacement is established as necessary.

Qt/Metal, unrelated OpenGL behavior, publication, broad optional modeling wrappers and other workspace migrations remain excluded. Packaging/platform-matrix evidence was not independently regenerated because builds and installations were prohibited for this review.

## 1. Findings

### [P2-8] Nested empty wrappers still impose the wrong dimension on Hull and Difference

**Location:** `src/pythonopenscad/m3dapi.py:1084–1099`, `1106–1111`, and `1450–1462`.

**Invariant and responsible component:** Ignoring a disabled subtree must not make a wholly planar composition incompatible. Boolean/hull reducers own dimensional inference and must handle empty operands without manufacturing incompatible backend objects.

The original direct disabled-child example passes because `renderChildren()` skips the child. A surviving wrapper around disabled children follows a different path: `_union([])` returns an empty `RenderContextManifold`. `_hull()` and `_difference()` then select the first operand’s concrete type without accounting for this empty wrapper.

**Reproduction:**

```python
import pythonopenscad as p
from pythonopenscad.m3dapi import M3dRenderer

empty = p.Union()(p.Square(1).add_modifier(p.DISABLE))

p.Hull()(empty, p.Square(1)).linear_extrude(
    height=1
).renderObj(M3dRenderer())
# TypeError: batch_hull(): incompatible function arguments

p.Difference()(empty, p.Square(1)).linear_extrude(
    height=1
).renderObj(M3dRenderer())
# ValueError: All solid objects must be manifolds
```

Reversing the two children renders successfully in both cases, with unit extrusion volume. The first expression’s hull should contain the surviving unit square. The second expression’s difference should be empty because its first operand is empty.

**Impact:** Valid planar trees still crash after subtree disabling. The changelog’s claim that disabled/empty inputs preserve dimensionality is not yet satisfied.

**Required correction:** Carry neutral emptiness consistently through dimensional consumers or infer backend dimension without letting an empty wrapper dictate it. Preserve Boolean operand position: an empty first Difference operand must remain empty, rather than being discarded.

**Closure test:** Exercise nested all-disabled wrappers in both operand positions for Hull and Difference, through extrusion. Require hull volume 1 in both orders, difference volume 0 with empty first operand and volume 1 with empty second operand. Retain the original wrapper-permutation tests.

**Classification:** Continuing bounded nonarchitectural root from original P2-8.

### [P2-11] Directly disabling a root node invokes an unconstructible neutral context

**Location:** `src/pythonopenscad/m3dapi.py:339`, `696`, `712–713`; fixed-output callers include `cube()` at line 839 and `linear_extrude()` at lines 1354–1360.

**Invariant and responsible component:** `DISABLE` means “ignore this subtree.” The skip checker must return a valid empty result. Fixed-output nodes must retain an output suitable for their documented backend consumers.

`RenderStateCheck.THIS_CLASS` now defaults to `RenderContext`, but that class uses `@dataclass(init=False)`. Its generated skip path therefore calls a constructor accepting no arguments as `RenderContext(renderer)`.

**Reproduction:**

```python
p.Cube(1).add_modifier(p.DISABLE).renderObj(M3dRenderer())
# TypeError: RenderContext() takes no arguments

p.Union()(p.Cube(1)).add_modifier(p.DISABLE).renderObj(M3dRenderer())
# Same TypeError

p.Square(1).linear_extrude(height=1).add_modifier(
    p.DISABLE
).renderObj(M3dRenderer())
# Same TypeError
```

These fail during rendering itself, before any extraction or export call. Renderer depth returns to zero afterward, so traversal cleanup does not repair the failed render.

**Impact:** Disabling an entire 3D model or wrapper crashes. Parent traversal hides this defect in existing regressions by filtering directly disabled children before invoking their renderer.

**Required correction:** Make the neutral skipped-result path constructible and usable, and use concrete empty contexts where the operator fixes its output dimension. Ensure the root path obeys the same ignore-subtree contract as nested traversal.

**Closure test:** Render disabled roots directly: a 3D primitive, neutral wrapper and extrusion. Require successful emptiness and working 3D extraction where applicable. Repeat using the same renderer and verify subsequent enabled rendering succeeds.

**Classification:** New bounded nonarchitectural constructor/checker-selection defect.

### [P2-12] Planar DEBUG partitioning changes twisted-extrusion geometry

**Location:** `src/pythonopenscad/m3dapi.py:1393–1412`, especially the separate `build(normal)` and `build(debug, 0.5)` calls.

**Invariant and responsible component:** DEBUG is a highlighting modifier. It must preserve the modeled solid and its export. `_extrude_planar()` owns transferring planar highlight metadata across the extrusion boundary.

The helper splits the planar solid into normal/debug regions and extrudes each independently. Finite-slice twisted extrusion is sensitive to those additional partition boundaries; unioning the resulting solids does not reproduce extrusion of the original unified profile.

**Reproduction:**

```python
def profile(debug=False):
    a = p.Square(2)
    if debug:
        a.add_modifier(p.DEBUG)
    return p.Union()(a, p.Square(2).translate([1, 0, 0]))

def solid(model):
    return model.renderObj(M3dRenderer()).get_solid_manifold()

plain = solid(profile().linear_extrude(
    height=3, twist=90, slices=3
))
highlighted = solid(profile(True).linear_extrude(
    height=3, twist=90, slices=3
))
```

Observed:

```text
plain.volume()                    16.203885181789904
highlighted.volume()              15.438518317059724
(plain - highlighted).volume()     0.7653668647301792
(highlighted - plain).volume()     0.0
```

Both return backend `NoError`. Applying DEBUG outside the completed extrusion preserves the plain volume `16.203885181789904`. With zero twist, both versions give volume 18; with 180° twist, their volumes diverge further. In-memory STL conversion retains the differing geometry.

**Impact:** Highlighting part of an otherwise identical planar input removes solid volume from generated and exported models. This is a correctness defect in the newly introduced modifier/extrusion path, beyond the original CrossSection property-call crash.

**Required correction:** Preserve one geometry construction for the unified solid and transfer highlight properties without changing its extrusion tessellation. Keep background geometry separate according to its existing shell semantics.

**Closure test:** Compare plain, partially highlighted and externally highlighted extrusions using identical height, slices, twist and scale. Require zero volume in both directional geometric differences, matching bounds and matching exported geometry, while preserving the intended alpha regions. Include the overlapping-square reproduction above.

**Classification:** New bounded nonarchitectural algorithm defect at the existing planar extrusion boundary.

## 2. Invariant analysis

The following attacks held within their tested boundaries:

- Original grouped intersection and multi-child reduction counterexamples now produce expected geometry.
- Axis-specific rotation bounds and independent mixed-angle vertex checks pass.
- Planar resize, negative-profile revolve and explicit-zero taper cases pass.
- Original planar modifier exceptions are removed; tested background geometry stays outside solid output.
- SHOW_ONLY reuse/recovery, repeated consolidation and insertion regressions pass. Transform ownership changes did not fail the tested bounds, volume and STL checks.
- Manifold 4 property-layout, mesh-ingestion and viewer-conversion regressions pass.
- A polygon with a hole extrudes to volume 12.
- Pentagonal prisms with input vertices tilted by 0°, 25° and 90° return `NoError` and volume approximately `4.7552827`.
- The historical gallery and its headless export checks pass.

These successes do not cover direct disabled-root dispatch, every consumer of nested emptiness, or geometric invariance under partial highlighting. The three blocking reproductions exercise those gaps.

## 3. Risks and next action

Documented precision limitations and unexposed advanced operations remain outside the blocker set. GUI behavior, publication and rebuilt distribution matrices were not independently executed.

The next action is one bounded remediation patch addressing P2-8, P2-11 and P2-12, followed by review of its exact clean tuple and verification of these reproductions plus the inherited regressions.
