# Manifold4 Renderer — State-AXIS REVIEW

**Review object:** Python OpenSCAD 2.3.0rc1, entire Manifold adapter at `3a9c913a70cd7217b2425756f7b0990410fd5608`, in `D:/projects/limbo/anchorscad-wz/artifacts/release-2.3.0rc1/remediation-1`. Controlling documents: `dev-docs/Manifold4-Release-DRAFT.md` and `dev-docs/Manifold4-Renderer-Remediation-1-DRAFT.md`. HEAD matched and Git status was clean at both start and end.

**Baseline:** Original source `c51d2289ccffa305f269f8afe27ff565ed904ef1`; previously reviewed candidate `de970973ffe707e4c5c811dc93a4e1f21bba4275`. Sources read directly from the verified clean checkout; changes inspected with Git diffs.

**Date:** 2026-12-21.

**Axis:** State semantics, mutation and ownership boundaries, recovery, dimensional transitions, and the public Surface mandate. Independent, adversarial, read-only. Nothing here relies on the current-round peer review. Filed verbatim by the lane owner.

**Verdict: NO-GO** — two P2 findings block acceptance; one additional P3 finding is nonblocking. All original State counterexamples are corrected. I pre-commit to GO on a revision resolving P2-12 and P2-13 as specified, subject to focused verification of that revision.

---

## Prior-finding closure table

As the fresh replacement State reviewer, I independently reran every original State counterexample, including the nonblocking documentation case. These reruns satisfy originating-closure duties. Closure of the original examples does not imply that their broader state boundaries are defect-free.

| ID | Disposition claimed | Verified on corrected tree | Status |
|---|---|---|---|
| P2-1 | M2: remove accidental tuple reductions | Original two-child projection, offset and fill constructions extruded successfully; volumes 2, 18 and 2. | Closed |
| P2-2 | M1: union each intersection operand first | Original disjoint-union/containing-box examples returned volume 2 in both 3D and 2D followed by extrusion. Suite also exercised order and translation variants. | Closed |
| P2-3 | M12: scope SHOW_ONLY to one traversal | Same renderer returned volume 1 after successful SHOW_ONLY rendering and modifier removal. Original malformed SHOW_ONLY polyhedron raised `ManifoldError`; subsequent cube returned volume 1. State recovered to depth 0 and suppression false. Nested sibling suppression regression passed. | Closed |
| P2-4 | M9: default extrusion scale only on `None` | Scalar `0`, scalar `0.0` and `[0,0]` each produced volume 4; omitted/default scale produced volume 12. | Closed |
| P2-5 | M7: retain planar modifier metadata until extrusion | Original DEBUG square extruded to solid volume 1; TRANSPARENT square produced zero solid volume and shell volume 1. Viewer-boundary arrays were finite. | Closed |
| P2-6 | M5: dimension-aware resize bounds | Original square resized to `[2,2,0]` then extruded returned volume 4. Translated, rotated and automatic-size regression cases passed. | Closed |
| P2-7 | M8: skip disabled children without selecting their dimension | Original disabled Translate/enabled Square union returned volume 1 in both orders. Wrapper variants passed. A distinct empty-wrapper extension remains in P2-13. | Closed for original counterexample |
| P2-8 | M10: handle empty reductions before indexing | Original disabled-only projection and intersection returned empty geometry. Empty offset, fill, linear extrusion and rotate extrusion also succeeded. Additional empty-wrapper failures appear in P2-13. | Closed for original counterexamples |
| P2-9 | M13: clear pending transform after consolidation | Original translated cube retained X bounds `[2,3]` before and after repeated consolidation. Suite additionally checked combined transforms, shells and STL vertices. | Closed |
| P2-10 | M11: normalize named RGB/RGBA entries | `Color("transparent")` rendered successfully with mesh alpha 0; explicit alpha override produced 0.7. | Closed |
| P2-11 | M14: correct insertion helper calls and transform ownership | Both original untransformed insertion calls succeeded. Independent translated/disjoint insertion probes produced solid volume 2, correct solid/shell bounds, and unchanged original context. | Closed |
| P3-1 | D1: document backend-specific hex limitation | Both original hex strings still raise `ValueError`, now accurately documented in README and the Color docstring, with named/vector alternatives. | Closed |

## Changed-range analysis

The range `de970973ffe707e4c5c811dc93a4e1f21bba4275..3a9c913a70cd7217b2425756f7b0990410fd5608` changes seven files: `m3dapi.py`, the Color docstring in `base.py`, remediation tests, README, CHANGELOG, the amended DRAFT, and one release-stager inclusion.

The production changes address the merged dispositions: operand grouping, reduction values, rotations, resize, negative-X revolve, planar modifiers, disabled/empty propagation, zero scale, named transparency, traversal recovery, consolidation and insertion ownership. Documentation and staging changes support those corrections. I found no unrelated production expansion.

Two implementation details deserve explicit qualification:

- The amended DRAFT says fixed-output primitives and extrusion retain concrete contexts when skipped. Their dispatch actually changed to generic `RenderStateCheck.check`, whose skip constructor is unusable: P2-12.
- Empty dimensional selection was improved in `_union`, but `_hull` and `_difference` still allow an empty wrapper's 3D fallback to control a planar operation: P2-13.

**New architectural root causes: none identified.** P2-12 is a bounded checker/constructor error. P2-13 is incomplete handling of the already identified dimensional-empty boundary. P3-2 is a bounded metadata propagation omission. None requires redesigning traversal or introducing another subsystem.

## 0. Evidence base

Read and inspected:

- Cold public surface first: README, MANIFOLD4, and renderer/context public signatures.
- Complete generated State prompt, applicable review-loop instructions, AGENTS, RELEASE, both controlling DRAFTs, original State report and merged remediation plan.
- `m3dapi.py`, particularly transforms and contexts at lines 293–677; traversal and renderer state at 695–831; primitive/mesh dispatch at 833–1076; and composition, dimensional consumers, modifiers and transforms at 1078–1648.
- Relevant `base.py` model mutation and child handling, public transformation specifications and dispatch; `modifier.py`; and `viewer/model.py` conversion.
- All 262 lines of `tests/renderer_remediation_test.py`, relevant Manifold 4 tests, gallery tests, test fixture and pytest configuration.
- Changed-range diff/stat, original-baseline diff/stat, changelog and release-stager changes.

Runtime verified using the permitted isolated interpreter:

- Python 3.10.16.
- `manifold3d` 4.0.0.
- Candidate imports resolved into the frozen checkout's `src/pythonopenscad`.

One headless suite was run:

```powershell
$env:PYTHONDONTWRITEBYTECODE='1'
./.venv/Scripts/python.exe -B -m pytest -p no:cacheprovider -q tests --basetemp D:/projects/limbo/anchorscad-wz/artifacts/review-state-r1/pytest
```

Result: **159 passed, 1 GUI test deselected, 1 warning**, in 2.49 seconds. The warning concerned existing PyOpenGL logging configuration. No second suite run occurred.

Independent inline probes used `python.exe -B -I -`, candidate imports and installed packages. They reran the original cases and attacked direct disabled roots, empty transformed operands, metadata consumers, renderer recovery, model mutation, input ownership and viewer conversion.

The first-use walkthrough followed README's sphere-minus-colored-cubes example. SCAD and STL output went into an automatically cleaned `TemporaryDirectory` outside the candidate. It succeeded with volume `3759.553832775124` and 1,936 exported triangles.

No dependencies, builds, GUI operations, candidate writes or Git mutations were performed.

## Problem, requirement provenance, and scope

The original user directive requires working Manifold 4 model generation, release preparation, the historical primitive gallery, and review of the entire renderer. The controlling DRAFT expressly includes existing CSG operations, transforms, dimensional transitions, modifiers and export. Thus failures in existing adapter paths remain relevant even when pre-existing.

The existing supported route is feasible: README's example, gallery/export checks and the full headless suite succeed. No replacement backend, infrastructure change, advanced modeling wrapper or independent external verifier is necessary.

Both blockers concern invariants owned by this adapter: DISABLE must produce a composable empty result, and an empty subtree must not impose the wrong backend dimension on valid planar geometry. Their reproductions demonstrate concrete failures of required model generation. Local adapter corrections and focused regression tests are sufficient.

Release documentation, tests and controlled staging are authorized by release preparation. Installed Manifold is reference-only. Legacy sources, live experiments, Qt/Metal, unrelated viewer lifecycle work, publication and optional advanced operators remain outside this review's corrective scope. No unsupported prerequisite is imposed.

## 1. Findings

### [P2-12] Generic skip handling instantiates a context with no initializer

**Classification:** New bounded nonarchitectural defect.

**Location:** `m3dapi.py:339–340`, `696`, `712–713`; generic-check dispatch including `cube:839`, `sphere:855`, extrusion and transformation wrappers.

**Invariant and responsible component:** The adapter must turn a disabled subtree into usable empty rendering state. The generic checker selects `RenderContext`, but that class is declared `@dataclass(init=False)` and cannot accept `renderer` as a constructor argument.

**Reproduction:**

```python
import pythonopenscad as p
from pythonopenscad.m3dapi import M3dRenderer

p.Cube(1).add_modifier(p.DISABLE).renderObj(M3dRenderer())
```

Observed:

```text
TypeError: RenderContext() takes no arguments
```

The same failure occurred for directly rendered disabled Sphere, Translate, Union, Linear_Extrude and Rotate_Extrude nodes. Directly disabled planar primitives use the concrete CrossSection checker and do not exhibit this constructor failure.

The normal parent traversal skips directly disabled children before calling their renderer, which explains why the new parent-based regressions miss it.

**Impact:** A valid modifier applied to a top-level model crashes rendering. Fixed-output 3D primitives also lost the concrete skipped-context behavior described by the amended DRAFT.

**Required correction:** Use concrete checks for fixed-output nodes and a constructible, explicitly supported empty representation for dimension-preserving nodes. Ensure the chosen representation remains usable by its consumers. Merely changing the exception text is insufficient.

**Closure test:** Directly render disabled 3D primitives, extrusion nodes and dimension-preserving wrappers, including a planar wrapper. Verify successful empty results and same-renderer recovery; retain the parent permutation tests. The 3D results must remain usable for solid extraction/export.

Renderer recovery itself held after these exceptions: depth returned to zero, suppression was false, and a subsequent cube had volume 1.

### [P2-13] Empty transformed operands still select the wrong dimension in hull and difference

**Classification:** Bounded nonarchitectural defect extending the previously identified empty/dimensional propagation boundary.

**Location:** `m3dapi.py:1084–1097`, `_difference`; `1106–1112`, `_union` empty fallback; `1450–1464`, `_hull` first-operand class selection.

**Invariant and responsible component:** The adapter must permit modifier-driven empty intermediates to compose with valid planar geometry. An empty dimension-preserving wrapper must not force Manifold dispatch for CrossSection operands.

**Reproduction:**

```python
import pythonopenscad as p
from pythonopenscad.m3dapi import M3dRenderer

empty = p.Translate([0, 0, 0])(
    p.Square(1).add_modifier(p.DISABLE)
)

p.Hull()(empty, p.Square(1)).linear_extrude(
    height=1
).renderObj(M3dRenderer())
```

Observed:

```text
TypeError: batch_hull(): incompatible function arguments
```

Reversing the two Hull children succeeds with volume approximately 1.

The Translate's children disappear during traversal. `_union([])` returns an empty `RenderContextManifold`; `_hull` then selects `Manifold.batch_hull` from that first operand and passes it CrossSection geometry.

A second affected consumer:

```python
p.Difference()(empty, p.Square(1)).linear_extrude(
    height=1
).renderObj(M3dRenderer())
```

Observed:

```text
ValueError: All solid objects must be manifolds
```

The expected subtraction from an empty left-hand operand is empty geometry. Reversing this Difference succeeds with unit volume.

**Impact:** Ordinary modifier-driven emptiness still makes planar model generation fail. Hull remains order-dependent despite equivalent participating nonempty geometry.

**Required correction:** Make dimensional selection consistent across reducers and dimension-preserving empty wrappers. Hull must select the meaningful operand dimension. Difference must preserve left-hand subtraction semantics while handling empty operands without constructing a context containing the wrong backend type.

**Closure test:** Exercise the two Hull orders above, requiring unit volume and successful status. Exercise empty-left Difference, requiring successful empty extrusion, and empty-right Difference, requiring unit volume. Include an enabled wrapper containing only disabled descendants, rather than only wrappers directly marked DISABLE.

### [P3-2] Planar hull discards DEBUG metadata

**Classification:** New bounded nonarchitectural metadata propagation omission; nonblocking.

**Location:** `m3dapi.py:1450–1469`, `_hull`.

**Invariant and responsible component:** Planar DEBUG intent retained by the adapter must survive geometry-preserving consumers until the extrusion boundary assigns mesh properties.

**Reproduction:**

```python
model = p.Hull()(
    p.Square(1).add_modifier(p.DEBUG)
).linear_extrude(height=1)

solid = model.renderObj(M3dRenderer()).get_solid_manifold()
```

Observed solid volume is 1, but every mesh alpha value is **1.0**. Applying DEBUG to the Hull node instead produces alpha **0.5**. This one-child convex hull leaves the geometry unchanged, so there is no ambiguity about the region being highlighted.

`_hull` builds a new context without forwarding any `debug_regions`. Fill and offset preserved the modifier in equivalent independent probes.

**Impact:** The model remains correct for solid export, but preview highlighting silently disappears through planar Hull.

**Required correction:** Preserve appropriate transformed DEBUG regions when constructing planar Hull output.

**Closure test:** Verify the identity one-child example retains alpha 0.5 after extrusion; include transformed input and a separate normal region to guard against indiscriminate highlighting.

## 2. Invariant analysis

The following attacks did not reveal additional defects:

- **Traversal recovery:** Original successful and failed SHOW_ONLY sequences recovered correctly. Nested/color-derived suppression remained shared within a traversal.
- **Transform ownership:** Original consolidation stopped accumulating translation. Combined scale/rotation/translation, shells and STL vertex checks passed in the suite.
- **Insertion ownership:** Existing translated geometry remained at `[2,3]` on X; disjoint world-space insertion expanded solid bounds to `[2,6]`; shell insertion remained separate; originals were unchanged.
- **Model mutation:** Reusing a renderer after changing Cube size produced volumes 1 and 8 while the earlier context retained volume 1.
- **Quality mutation:** Changing Sphere `_fn` from 16 to 64 produced 128 versus 2,048 triangles; the earlier manifold retained 128.
- **Malformed input isolation:** A cube mesh missing a triangle raised `ManifoldError: Not manifold`. Vertex/index arrays remained unchanged and the renderer subsequently produced a valid cube.
- **Viewer ownership:** Mutating `Model.from_manifold(...).data` did not mutate the source manifold's vertex properties.
- **Planar modifier boundary:** Direct DEBUG/BACKGROUND extrusion worked; fill and offset preserved alpha 0.5; mixed-region and Boolean regression cases passed.
- **Compatibility route:** The 17-context historical gallery and its per-part STL checks passed within the permitted suite.

No production cache population path was identified; unused cache machinery was not elevated into a stale-render finding. No concurrency, cancellation or persistence guarantee was invented.

## 3. Risks and next action

The passing suite establishes useful compatibility coverage, but it misses direct disabled-root rendering and enabled wrappers whose descendants are all disabled. Those omissions explain the two remaining blockers.

This review did not rebuild or independently inspect newly installed wheel/sdist executions, launch a viewer, or validate other platforms. Float32 precision and unexposed advanced backend operations remain documented limitations.

**Next action:** Apply one bounded correction for P2-12 and P2-13, preferably include P3-2, add the stated regression cases, and submit a clean frozen revision for focused verification. Preserve the existing publication prohibition and legacy/live experiments.
