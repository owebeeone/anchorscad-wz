# Manifold4 Renderer — Code-AXIS REVIEW

**Review object:** Python OpenSCAD 2.3.0rc1, entire Manifold rendering adapter in `D:/projects/limbo/anchorscad-wz/artifacts/release-2.3.0rc1/candidate-final` at `de970973ffe707e4c5c811dc93a4e1f21bba4275`, governed by `dev-docs/Manifold4-Release-DRAFT.md` at that revision. HEAD matched and tracked/untracked status was clean at both review boundaries.

**Baseline:** `c51d2289ccffa305f269f8afe27ff565ed904ef1`. Sources were read from the clean candidate checkout; changes were inspected using `git diff baseline..HEAD`.

**Date:** 2026-12-21

**Axis:** Code: architecture, public dispatch, geometry semantics, dimensional compatibility, Manifold 4 API behavior, mesh properties and export. Independent, adversarial, read-only. The other axis runs in parallel; nothing here relies on it. Filed verbatim by the lane owner.

**Verdict: NO-GO** — ten P2 findings block acceptance; one additional P3 finding is nonblocking. The passing historical gallery and headless suite do not establish correctness for the compositions reproduced below.

---

## 0. Evidence base

Read:

- The complete generated canonical Code review prompt and applicable `review-loop/SKILL.md`.
- Candidate `AGENTS.md`, `RELEASE.md`, and controlling `dev-docs/Manifold4-Release-DRAFT.md`.
- `src/pythonopenscad/m3dapi.py`, lines 1–1951: STL conversion, transforms, contexts, state/modifier handling, primitives, mesh ingestion, triangulation, booleans, 2D construction, extrusion, projection, offset, fill, colors and dispatch.
- Relevant `src/pythonopenscad/base.py` public argument definitions and dispatch, particularly lines 889–977, 1107–1142, 1226–1277, 1301–1509, 1513–1685 and 1740–1931.
- `src/pythonopenscad/modifier.py` and public exports in `src/pythonopenscad/__init__.py`.
- `src/pythonopenscad/viewer/model.py`, particularly the `from_manifold()` layout conversion. OpenGL window behavior was excluded.
- `MANIFOLD4.md`, candidate changelog, relevant README claims, dependency declarations in `pyproject.toml`, existing adapter tests, Manifold 4 tests, gallery regression and output-isolation fixture.
- Baseline-to-candidate implementation diff and change statistics.

Verified runtime:

- Python 3.10.16.
- Installed `manifold3d` 4.0.0.
- `pythonopenscad` imports resolved into the frozen candidate’s `src/pythonopenscad`.
- Installed primary API documentation for `CrossSection.__init__()` and `CrossSection.revolve()` was inspected through runtime docstrings.

Ran the permitted headless suite once:

```powershell
$env:PYTHONDONTWRITEBYTECODE='1'
& './.venv/Scripts/python.exe' -B -m pytest -p no:cacheprovider -q tests --basetemp D:/projects/limbo/anchorscad-wz/artifacts/review-code/pytest
```

Result: **87 passed, 1 deselected**, in 2.78 seconds, with one existing PyOpenGL configuration warning. No GUI test ran.

Ran read-only inline geometry probes through the candidate interpreter with `-B -I -`. These exercised nested intersection, multi-child projection/offset/fill, rotations, 2D resize, positive/negative-profile revolve, debug/background modifiers, disabled transformed 2D children, empty inputs, zero-scale extrusion, polygon holes, polygon-face triangulation and an in-memory STL export.

Reproduction expressions below use:

```python
import pythonopenscad as p
from pythonopenscad.m3dapi import M3dRenderer

def render(model):
    return model.renderObj(M3dRenderer()).get_solid_manifold()
```

For 2D results, inspect the returned context’s CrossSection objects or extrude the result.

At both start and end:

```text
git rev-parse HEAD
de970973ffe707e4c5c811dc93a4e1f21bba4275

git status --porcelain --untracked-files=all
<no output>
```

No code, dependencies or Git state were modified. No windows were launched. Export probing used `io.BytesIO`; pytest output remained outside the candidate.

## Problem, requirement provenance, and scope

The original directive requires actual Manifold 4 model generation, release preparation, preservation of legacy/local experiments, and a review of the entire existing rendering adapter because its correctness is in question. The controlling DRAFT explicitly includes booleans, transforms, polygons, extrusion, projection, offset, fill, colors, debug/background shells and export.

The demonstrated problem is broader than explicit Manifold 4 signature compatibility: valid public model trees can crash or silently produce the wrong geometry. Several defects predate the migration. They remain in scope because the review authority expressly covers the complete adapter.

Each blocking finding concerns an invariant enforced by this adapter or its public dispatch. None requires independent verification by a different component, a new dependency, a different viewer, or exposure of additional Manifold operators. Remedies can stay within existing rendering/context code and focused regression coverage.

The installed Manifold 4 route is demonstrably feasible: all 87 existing tests passed, the historical gallery passed, and additional geometry probes succeeded. No dependency or infrastructure replacement is established as necessary.

The release changes to backend calls, property layout, fragmentation and tests fit the authorized objective. I found no concrete unauthorized scope expansion blocking this deliverable. Gearu execution, publication, Qt/Metal, unrelated OpenGL behavior and other workspace migrations were excluded. Documented unimplemented Minkowski/import/surface support is not treated as a new release prerequisite.

Localized remedies are identified below. Existing successful alternatives—such as explicitly grouping children into a union before projection—help isolate the responsible code but do not make the failing public forms correct.

## 1. Findings

### [P2-1] Intersection flattens union operands into separate intersection operands

**Location:** `src/pythonopenscad/m3dapi.py:1113–1125`, especially line 1114.

**Invariant and owner:** The adapter must preserve model-tree grouping. Intersecting a union with a containing solid must retain that union. `_intersection()` is responsible for reducing each child to its geometry before combining children.

**Reproduction:**

```python
a = p.Cube(1)
b = p.Cube(1).translate([2, 0, 0])
clip = p.Cube([3, 1, 1])

render(p.Intersection()(p.Union()(a, b), clip)).volume()
# Actual: 0.0

render((a * clip) + (b * clip)).volume()
# Actual: 2.0
```

The union context contains two solids. `_intersection()` flattens those solids without first merging the individual operand, effectively computing `a ∩ b ∩ clip`. Because `a` and `b` are disjoint, it erases both.

**Impact:** Valid nested CSG silently loses geometry while returning Manifold `NoError`. The reproduced result exported as an 84-byte binary STL containing zero triangles.

**Required correction:** Merge each child’s solids into its own union before intersecting child operands. Preserve the existing shell policy separately.

**Closure test:** Assert that the grouped expression above has volume 2 and agrees geometrically with the distributive expression. Add the analogous nested 2D case.

### [P2-2] Multi-child projection, offset and fill wrap their union in a tuple

**Location:** `src/pythonopenscad/m3dapi.py:1173–1177`, `1471–1478`, and `1508–1518`.

**Invariant and owner:** Existing parent operators accept multiple children and must apply their operation to the children’s union. Their reduction expressions must yield a backend object.

**Reproduction:**

```python
p.Projection()(
    p.Cube(1),
    p.Cube(1).translate([2, 0, 0]),
).renderObj(M3dRenderer())
# AttributeError: 'tuple' object has no attribute 'project'

p.Offset(delta=1)(
    p.Square(1),
    p.Square(1).translate([4, 0, 0]),
).renderObj(M3dRenderer())
# AttributeError: 'tuple' object has no attribute 'offset'

p.Fill()(
    p.Square(1),
    p.Square(1).translate([4, 0, 0]),
).renderObj(M3dRenderer())
# AttributeError: 'tuple' object has no attribute 'to_polygons'
```

All three contain the same reduction error:

```python
(sum(solids[1:], start=solids[0]),)
```

The trailing comma produces a tuple instead of the merged CrossSection or Manifold.

**Impact:** Ordinary multi-child public forms fail. Explicitly grouping the cubes in `Union()` produces projection area 2; grouping the squares before offset produces area 18, confirming the existing backend route works.

**Required correction:** Return the merged backend object from the nonempty reduction, without the enclosing tuple.

**Closure test:** Exercise all three public forms directly with two separated children. Assert projection area 2, offset area 18 and fill area 2; include the cut-projection branch.

### [P2-3] Euler rotation exchanges the public X and Y angles

**Location:** `src/pythonopenscad/m3dapi.py:293–299`, called from line 383.

**Invariant and owner:** The OpenSCAD-style vector `rotate([x, y, z])` must rotate about the corresponding axes in order. The adapter’s rotation-matrix construction owns this mapping.

**Reproduction:**

```python
render(p.Cube([2, 3, 4]).rotate([90, 0, 0])).bounding_box()
# Actual:   (0, 0, -2, 4, 3, 0)
# Expected: (0, -4, 0, 2, 0, 3)

render(p.Cube([2, 3, 4]).rotate([0, 90, 0])).bounding_box()
# Actual:   (0, -4, 0, 2, 0, 3)
# Expected: (0, 0, -2, 4, 3, 0)
```

`_rotPitchRollYaw(*a)` binds the first public angle to `pitch`, but uses it in `_rotYSinCos`; the second angle is used in `_rotXSinCos`.

**Impact:** Models retain volume and successful status while moving into the wrong position and orientation. Volume-only tests cannot detect this.

**Required correction:** Map public vector components to X, Y and Z rotations explicitly, retaining the intended matrix composition order.

**Closure test:** Check asymmetric-box bounds for each single-axis vector rotation and transformed vertices for a mixed-angle rotation.

### [P2-4] Scalar rotation defaults to the X axis and collapses planar geometry

**Location:** `src/pythonopenscad/m3dapi.py:385–386`.

**Invariant and owner:** OpenSCAD-style scalar rotation without an explicit axis rotates in the XY plane about Z. `RenderContext.rotate()` owns that default.

**Reproduction:**

```python
solid = render(
    p.Square([2, 1]).rotate(90).linear_extrude(height=1)
)
solid.volume()
# Actual: 0.0
solid.bounding_box()
# Actual: (0, 0, 0, 2, 0, 1)
```

The expected extrusion has volume 2 and bounds `(-1, 0, 0, 0, 2, 1)`. The code instead rotates about X; conversion back to a CrossSection collapses the square’s Y extent.

**Impact:** A common 2D transform silently destroys geometry. Scalar 3D rotation also uses the wrong default axis.

**Required correction:** Use Z for the scalar/no-axis form; retain explicit-axis rotation behavior.

**Closure test:** Verify bounds and area for a rotated asymmetric rectangle, volume 2 after extrusion, and equivalence between scalar rotation and explicit Z-axis rotation.

### [P2-5] Resize assumes every context has a 3D Manifold

**Location:** `src/pythonopenscad/m3dapi.py:484–531`, particularly line 517.

**Invariant and owner:** The existing public resize transformation must work on supported planar geometry. Context-specific bounding-box extraction belongs to the renderer/context implementation.

**Reproduction:**

```python
render(
    p.Square([2, 1])
    .resize([4, 2, 0])
    .linear_extrude(height=1)
)
# AttributeError:
# 'RenderContextCrossSection' object has no attribute 'get_solid_manifold'
```

`getResizeScale()` unconditionally calls `self.get_solid_manifold()`, which exists only on the Manifold context.

**Impact:** 2D resize cannot render through the public API. The comparable 3D resize probe succeeded.

**Required correction:** Obtain transformed bounds according to context dimensionality and compute planar scale without treating the absent Z dimension as a nonzero extent.

**Closure test:** Assert the example yields volume 8 and XY dimensions 4×2; include planar `auto` scaling and a translated input.

### [P2-6] Entirely negative-X revolve profiles are accepted but discarded by Manifold

**Location:** `src/pythonopenscad/m3dapi.py:1318–1331`.

**Invariant and owner:** The adapter explicitly accepts a profile entirely on either side of the Y axis. It must translate that supported profile convention into Manifold’s positive-X revolve contract.

**Reproduction:**

```python
render(
    p.Square(1).translate([2, 0, 0])
    .rotate_extrude(_fn=32)
).volume()
# 15.607225761290259

render(
    p.Square(1).translate([-3, 0, 0])
    .rotate_extrude(_fn=32)
).volume()
# 0.0, NoError
```

These profiles describe the same full annular volume. The adapter’s `min_x < 0` branch computes a positive radius but passes the unchanged negative-X CrossSection to `revolve()`.

Installed Manifold 4 documentation explicitly states that contours entirely on negative X are ignored, producing an empty Manifold without error.

**Impact:** An input accepted by the adapter silently becomes empty, despite the adapter explicitly distinguishing this supported case from an axis-crossing profile.

**Required correction:** Normalize entirely negative-X profiles into the backend’s supported half-plane, preserving the intended angular orientation for partial revolves.

**Closure test:** Assert equal full-revolve geometry for the mirrored profiles above. Add a partial negative-profile revolve with independently checked angular placement.

### [P2-7] Debug and background modifiers apply Manifold properties to CrossSections

**Location:** `src/pythonopenscad/m3dapi.py:784–801`, reached through `RenderStateCheck.check()` at lines 705–708.

**Invariant and owner:** The controlling DRAFT includes debug/background modifiers in the complete rendering scope. Modifier application must respect whether the rendered geometry is 2D or 3D.

**Reproduction:**

```python
p.Square(1).add_modifier(p.DEBUG).renderObj(M3dRenderer())
# AttributeError: 'CrossSection' object has no attribute 'num_prop'

p.Square(1).add_modifier(p.BACKGROUND).renderObj(M3dRenderer())
# Same AttributeError
```

`apply_debug()` and `apply_transparent()` unconditionally call `_apply_alpha()`. That enters `set_property()`, which assumes a property-bearing Manifold.

**Impact:** Supported planar primitives cannot carry these public modifiers. Placing either modified square inside a linear extrusion also fails before extrusion begins.

**Required correction:** Handle planar modifier state without invoking Manifold-only property APIs; preserve solid-versus-shell semantics.

**Closure test:** Apply each modifier to both a primitive CrossSection and a transformed/grouped CrossSection. Assert no exception, debug retains solid geometry, and background moves geometry into the shell representation.

### [P2-8] Disabled dimension-neutral nodes manufacture 3D contexts inside 2D trees

**Location:** `src/pythonopenscad/m3dapi.py:696–697`, together with dimension-neutral dispatch such as `translate()` at line 1577.

**Invariant and owner:** `DISABLE` is documented as “ignore this subtree.” Disabling a transformed 2D child must not change the dimensional type of its containing operation.

**Reproduction:**

```python
render(
    p.Union()(
        p.Square(1).translate([4, 0, 0]).add_modifier(p.DISABLE),
        p.Square(1),
    ).linear_extrude(height=1)
)
# ValueError: All solid objects must be manifolds
```

Translate uses `RenderStateCheckManifold`. When disabled, its checker returns an empty `RenderContextManifold` before inspecting children. `_union()` chooses that first child’s context class and then rejects the surviving CrossSection.

**Impact:** Disabling one transformed planar child can prevent otherwise valid surviving geometry from rendering. This violates the modifier’s explicit ignore-subtree contract.

**Required correction:** Exclude disabled children from dimensional inference or provide dimension-neutral empty handling for operations whose output type follows their children.

**Closure test:** Assert the example yields the surviving unit extrusion, volume 1. Cover disabled transform/group nodes in both child positions and the all-disabled case.

### [P2-9] Scalar zero extrusion scale is replaced by the default scale

**Location:** `src/pythonopenscad/m3dapi.py:1370–1371`.

**Invariant and owner:** A provided extrusion scale of zero is meaningful: it tapers the top to a point. Only an omitted scale should receive the identity default.

**Reproduction:**

```python
render(p.Square(2).linear_extrude(height=3, scale=0)).volume()
# Actual: 12.0

render(p.Square(2).linear_extrude(height=3, scale=[0, 0])).volume()
# Actual: 4.0
```

The scalar and vector forms specify the same taper. `if not scale` treats scalar `0.0` as omission and replaces it with `(1.0, 1.0)`.

**Impact:** A requested pyramid becomes a prism, tripling this example’s volume while returning successful status.

**Required correction:** Default only when `scale is None`; normalize a provided scalar zero to `(0.0, 0.0)`.

**Closure test:** Assert scalar zero and vector zero produce equivalent pyramids with volume 4 and coincident top vertices. Retain a separate omitted-scale test yielding volume 12.

### [P2-10] Geometry-consuming operators index absent solids after valid subtree disabling

**Location:** `src/pythonopenscad/m3dapi.py:1173–1174`, `1317–1318`/`633–636`, `1368–1369`, `1471–1472`, and `1508–1509`.

**Invariant and owner:** Disabling the only input removes its geometry. Existing geometry-consuming operators must handle that empty result rather than crash while indexing a nonexistent solid.

**Reproduction:**

```python
p.Fill()(
    p.Square(1).add_modifier(p.DISABLE)
).renderObj(M3dRenderer())

p.Offset(delta=1)(
    p.Square(1).add_modifier(p.DISABLE)
).renderObj(M3dRenderer())

p.Square(1).add_modifier(p.DISABLE).linear_extrude(
    height=1
).renderObj(M3dRenderer())

p.Square(1).add_modifier(p.DISABLE).rotate_extrude(
).renderObj(M3dRenderer())

p.Cube(1).add_modifier(p.DISABLE).projection(
).renderObj(M3dRenderer())
```

All five reproduced `IndexError: tuple index out of range`.

**Impact:** A valid editing operation—disabling an input—makes parent rendering fail. Projection of background-only geometry also reproduces the failure because projection deliberately drops shells.

**Required correction:** Handle an empty solid reduction before indexing or requesting bounds, returning an empty context of the operator’s output dimension. Keep this separate from the nonempty multi-child tuple correction in P2-2.

**Closure test:** Exercise all five forms and their no-child equivalents. Assert appropriate empty outputs without exceptions, including background-only projection.

### [P3-1] The registered `transparent` color cannot be selected

**Location:** `src/pythonopenscad/m3dapi.py:174` and `1531–1539`.

**Invariant and owner:** A named color registered by the adapter must be consumable by its named-color conversion.

**Reproduction:**

```python
render(p.Cube(1).color("transparent"))
# ValueError: Color must be a 4-element array
```

`COLOUR_MAP["transparent"]` already contains RGBA. The string branch appends another alpha value, producing five components, which `with_color()` rejects.

**Impact:** This palette entry is unusable through the named-color API.

**Required correction:** Handle RGB and RGBA named entries distinctly, with a defined explicit-alpha override.

**Closure test:** Select `"transparent"` and inspect four-component RGBA output with alpha zero; test the explicit-alpha override as well.

## 2. Invariant analysis

The following attacks did not refute the candidate behavior tested:

- **Manifold 4 installation and public imports:** Candidate imports resolved correctly with the installed 4.0.0 backend. Existing tests passed without changing dependencies.
- **Historical gallery:** The approved 17-context gallery passed its existing generation and STL checks.
- **Ordinary primitives and simple CSG:** Existing tests verify mathematically checkable cube volumes, simple unions, differences and intersections.
- **RGBA/normal layout:** Existing tests passed for reserved normal channels, retained RGBA under backend rotation, legacy mesh colors, both run-transform layouts, viewer conversion and empty viewer meshes.
- **Circular quality:** Explicit `_fn=64` cylinder volume and global fragment-count tests passed. Curved sphere/cylinder/revolve/offset smoke tests also passed.
- **Mesh ingest:** Existing tolerance, incomplete-color rejection and degenerate-triangle cleanup tests passed.
- **Polygon holes:** A square with a hole extruded to volume 12. Reversing all contour windings retained that volume through the adapter’s existing fallback.
- **Polygon-face triangulation:** A closed pentagonal prism produced `NoError` and approximately the expected volume `4.7552825815`. Rotating its input vertices by 25° and 90° retained that volume within float precision.
- **Positive-profile revolve transforms:** A translated profile revolved through 90° produced the expected radial and height bounds.
- **3D resize:** An asymmetric box resized to the requested 4×2×6 dimensions.
- **Operator/backend feasibility:** Explicit grouping into a union made the reproduced projection and offset examples succeed, isolating P2-2 to adapter reduction.
- **Review isolation:** Final HEAD and clean status matched the starting tuple.

The successful checks have specific limits. Volume checks cannot reveal axis permutations, and positive volume alone cannot prove correct placement or CSG grouping. The adversarial examples expose those gaps without requiring additional infrastructure.

Mixed-dimensional modeling was inspected through context validation and dispatch. This review does not assert that arbitrary combinations of 2D and 3D geometry should be accepted; P2-8 concerns a wholly planar tree whose disabled node incorrectly changes its inferred dimension.

## 3. Risks and next action

Documented float32/precision limitations and unexposed advanced Manifold operations remain limitations rather than blockers imposed by this review. GUI behavior, publication, release packaging execution and platform matrices were not revalidated here.

The single next action is to prepare one scoped remediation patch addressing P2-1 through P2-10, with the specified geometry and modifier regressions, then obtain a Code-axis re-verdict on the revised frozen tuple. P3-1 can be corrected in that patch but does not independently block acceptance.
