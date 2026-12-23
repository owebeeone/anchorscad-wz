# Manifold4 Renderer — State-AXIS REVIEW

**Review object:** Python OpenSCAD 2.3.0rc1, entire Manifold adapter at `de970973ffe707e4c5c811dc93a4e1f21bba4275`, in `D:/projects/limbo/anchorscad-wz/artifacts/release-2.3.0rc1/candidate-final`. Controlling document: `dev-docs/Manifold4-Release-DRAFT.md` at that revision. HEAD matched and working tree was clean at both start and end.
**Baseline:** `c51d2289ccffa305f269f8afe27ff565ed904ef1`. Sources read directly from the verified clean checkout; changes inspected using `git diff BASELINE HEAD`.
**Date:** 2026-12-21.
**Axis:** State semantics, mutation boundaries, failure propagation, dimensional transitions, recovery, and the user-facing Surface mandate. Independent, adversarial, read-only. The other axis runs in parallel; nothing here relies on it. Filed verbatim by the lane owner.

**Verdict: NO-GO** — eleven P2 findings block acceptance; one additional P3 documentation finding.

---

## 0. Evidence base

Read, in this order:

- Cold public surface: `README.md`, `MANIFOLD4.md`, and public signatures in `base.py`, `modifier.py`, and `m3dapi.py`.
- Authority: complete generated State prompt, complete `review-loop/SKILL.md`, `AGENTS.md`, `RELEASE.md`, and `dev-docs/Manifold4-Release-DRAFT.md`.
- Implementation: `m3dapi.py`, including transforms, contexts, property conversion, render checks, state, primitives, mesh ingestion, Boolean operations, extrusion, projection, offset, color handling, and triangulation helpers. Particularly relevant ranges are lines 340–808 and 897–1617.
- Related dispatch: `base.py` model mutation and child handling at lines 755–1074; transformation and primitive dispatch at lines 1107–1931; all of `modifier.py`.
- Viewer boundary: `viewer/model.py`, especially `Model.from_manifold`; relevant rendering callers in `posc_main.py` and the original primitive gallery.
- Tests: `tests/m3dapi_test.py`, `tests/manifold_v4_test.py`, `tests/primitive_gallery_test.py`, `tests/conftest.py`, and `pytest.ini`.
- Release claims and scope: `CHANGELOG.md`, `pyproject.toml`, `gearu.toml`, `tools/stage_release.py`, `tools/check_release.py`, and baseline-to-HEAD diff/stat.

Runtime environment verified through the permitted isolated interpreter:

- Python 3.10.16.
- Installed `manifold3d` 4.0.0.
- `pythonopenscad.__file__` resolved inside the frozen candidate's `src/pythonopenscad`.

Headless suite:

```powershell
$env:PYTHONDONTWRITEBYTECODE='1'
./.venv/Scripts/python.exe -B -m pytest -p no:cacheprovider -q tests --basetemp D:/projects/limbo/anchorscad-wz/artifacts/review-state/pytest
```

The first invocation produced 87 setup errors because the mandated external basetemp parent did not exist. The lane owner created that external parent without changing the candidate. The identical retry produced **87 passed, 1 GUI test deselected, 1 warning**, in 2.96 seconds. No test suite was rerun after that successful execution. The warning concerned existing PyOpenGL logging configuration.

Additional inline geometry probes used only candidate imports, installed packages, standard-library temporary storage, and the permitted `.venv/Scripts/python.exe -B -I -` invocation. Reproductions below were observed directly.

The cold first-use walkthrough followed README's sphere-minus-colored-cubes example. SCAD and STL files were written inside `tempfile.TemporaryDirectory`, read back, and automatically removed. It succeeded: solid volume approximately `3759.553832775124`, exported STL containing 1,936 triangles.

No GUI was launched; no dependencies, source files, or Git state were changed.

## Problem, requirement provenance, and scope

The original authority requires actual Manifold 4 model generation, release preparation, validation using `PrimitiveCreator.create_primitive_models()`, and adversarial review of the **entire existing renderer**. The controlling DRAFT explicitly includes booleans, transforms, polygons, extrusion, projection, offset, fill, colors, modifiers, and export. Therefore pre-existing adapter defects remain relevant even when the compatibility diff did not introduce them.

The observed compatibility changes successfully exercise the existing backend route: the documented first-use example works, the complete headless suite passes, and property-layout tests pass. No new infrastructure or alternative backend is necessary to establish feasibility.

The blockers below concern behavior owned by Python OpenSCAD's adapter: operand grouping, transform ownership, render-local state, dimensional dispatch, accepted parameter values, and public context operations. Their remedies can remain inside the adapter and its regression tests. They do not require upstream Manifold changes, independent verification by another product, or advanced wrapper expansion.

Release tooling and supporting documentation are authorized by the release-preparation directive. Existing installed dependencies are reference-only during this review. The legacy source and live workzone were not inspected or modified. Qt/Metal, unrelated viewer lifecycle issues, publication, and broad advanced operators are excluded. No unsupported external prerequisite is imposed by this verdict.

The Surface walkthrough demonstrates that the basic public route works. The failures below arise when ordinary documented model composition, modifier state changes, or accepted public parameters extend that route. An in-memory modeling library does not require a new CLI lifecycle. The relevant lifecycle defect is renderer state that remains poisoned after a render, addressed in P2-3.

## 1. Findings

All reproduction snippets assume:

```python
import pythonopenscad as p
import manifold3d as m3d
from pythonopenscad.m3dapi import M3dRenderer

def solid(model):
    return model.renderObj(M3dRenderer()).get_solid_manifold()
```

### [P2-1] Multi-child fill, projection, and offset reduce to a tuple instead of geometry

**Location:** `m3dapi.py:1173–1175`, `1471–1473`, and `1508–1510`.

**Invariant and owner:** Each adapter operation must union its input solids into one backend geometry before invoking geometry methods. The three reductions wrap the multi-solid result in a one-element tuple.

**Reproduction:**

```python
solid(p.Projection()(
    p.Cube(1), p.Cube(1).translate([2, 0, 0])
).linear_extrude(height=1))

solid(p.Offset(delta=1)(
    p.Square(1), p.Square(1).translate([4, 0, 0])
).linear_extrude(height=1))

solid(p.Fill()(
    p.Square(1), p.Square(1).translate([4, 0, 0])
).linear_extrude(height=1))
```

Observed respectively:

- `AttributeError: 'tuple' object has no attribute 'project'`
- `AttributeError: 'tuple' object has no attribute 'offset'`
- `AttributeError: 'tuple' object has no attribute 'to_polygons'`

**Impact:** Valid multi-child compositions fail although their single-child equivalents work. These operators are explicitly within the release's required renderer scope.

**Required correction:** Return the summed geometry itself from each multi-solid reduction.

**Closure test:** Exercise the three exact multi-child examples. Their extruded volumes should be approximately 2, 18, and 2, respectively; statuses must succeed.

### [P2-2] Intersection flattens union members into separate intersection operands

**Location:** `m3dapi.py:1114–1125`, `_intersection`.

**Invariant and owner:** Intersection must preserve each child's represented solid set. A child context containing several union members represents their union, not a requirement that every member overlap.

**Reproduction:**

```python
model = p.Intersection()(
    p.Union()(p.Cube(1), p.Cube(1).translate([2, 0, 0])),
    p.Cube([3, 1, 1]),
)
solid(model).volume()
```

Observed volume: **0**. Required geometric volume: **2**. The equivalent 2D construction, followed by unit extrusion, also returns zero.

The implementation uses `_apply_transforms`, then intersects every member individually. Disjoint members inside a union therefore annihilate the result.

**Impact:** Ordinary nested CSG silently produces incorrect solids with successful backend status.

**Required correction:** Merge the solids belonging to each operand before intersecting operands.

**Closure test:** Assert volume 2 for both the 3D example and its Square/unit-extrusion equivalent. Include reordered operands and transformed unions.

### [P2-3] SHOW_ONLY state survives both successful and failed top-level renders

**Location:** `m3dapi.py:709–712`, `724–733`, and `752–778`.

**Invariant and owner:** Traversal suppression belongs to one render traversal. Removing a modifier or recovering from a failed render must not silently suppress subsequent models rendered through the same public renderer.

**Reproduction:**

```python
renderer = M3dRenderer()
model = p.Cube(1).add_modifier(p.SHOW_ONLY)

model.renderObj(renderer).get_solid_manifold().volume()  # 1
model.remove_modifier(p.SHOW_ONLY)
model.renderObj(renderer).get_solid_manifold().volume()  # observed 0
```

`renderer.is_skip_rest()` remains `True`.

A failed render also poisons the renderer:

```python
renderer = M3dRenderer()
bad = p.Polyhedron(
    points=[[0, 0, 0], [1, 0, 0], [0, 1, 0]],
    faces=[[0, 1, 2]],
).add_modifier(p.SHOW_ONLY)

try:
    bad.renderObj(renderer)
except m3d.ManifoldError:
    pass

p.Cube(1).renderObj(renderer).get_solid_manifold().volume()
```

Observed: the malformed mesh raises `Not manifold`, then the valid cube returns volume **0**. The `finally` clause commits suppression even during failure, and no top-level boundary resets it.

**Impact:** Repeated rendering and recovery silently yield empty models after a modifier is removed or an exception is handled.

**Required correction:** Scope traversal state to a top-level render, sharing it only with nested/color-derived renderers during that traversal. Restore state on failure as well as success.

**Closure test:** Run both sequences above with the same renderer; the subsequent valid cube must have volume 1. Also verify that SHOW_ONLY still suppresses siblings within its original traversal.

### [P2-4] Scalar extrusion scale zero is replaced by the default scale

**Location:** `m3dapi.py:1370–1371`, `_linear_extrude`.

**Invariant and owner:** An explicitly supplied accepted parameter must retain its meaning. Scalar scale zero must agree with vector scale `[0, 0]`.

**Reproduction:**

```python
solid(p.Square(2).linear_extrude(height=3, scale=0)).volume()
solid(p.Square(2).linear_extrude(height=3, scale=[0, 0])).volume()
```

Observed volumes: **12** versus **4**. `scale=0.0` also returns 12. The scalar zero becomes `(1, 1)` because the code tests truthiness instead of absence.

**Impact:** A requested tapered extrusion silently becomes a prism.

**Required correction:** Default only when `scale is None`, then normalize scalar scale to a pair.

**Closure test:** Assert scalar `0`, scalar `0.0`, and `[0, 0]` all produce volume 4 and the same bounds; retain default-scale prism coverage.

### [P2-5] DEBUG and TRANSPARENT apply Manifold properties directly to CrossSection objects

**Location:** `m3dapi.py:702–707`, `784–801`, and `639–677`.

**Invariant and owner:** Modifiers accepted on 2D modeling nodes must preserve a renderable dimensional state. The adapter must not invoke Manifold-only property APIs on CrossSection.

**Reproduction:**

```python
solid(p.Square(1).add_modifier(p.DEBUG).linear_extrude(height=1))
solid(p.Square(1).add_modifier(p.TRANSPARENT).linear_extrude(height=1))
```

Both raise:

```text
AttributeError: 'CrossSection' object has no attribute 'num_prop'
```

**Impact:** Debugging or marking a 2D profile as background prevents subsequent model generation. This concerns adapter modifier propagation, not deferred OpenGL transparency behavior.

**Required correction:** Handle 2D modifier state without assigning Manifold properties to CrossSection objects; propagate the appropriate solid/shell and highlight information through extrusion.

**Closure test:** Exercise both exact constructions. DEBUG must preserve the unit solid; TRANSPARENT must produce the corresponding extruded shell without adding it to the exported solid. Verify successful status and finite viewer-boundary properties.

### [P2-6] Resize assumes every context exposes a 3D manifold

**Location:** `m3dapi.py:515–519`, `getResizeScale`; public dispatch at `base.py:1347–1348`.

**Invariant and owner:** The public resize transformation must operate on 2D profiles as well as 3D solids. Its size calculation must use the context's dimension and transformed bounds.

**Reproduction:**

```python
solid(p.Square(1).resize([2, 2, 0]).linear_extrude(height=1))
```

Observed:

```text
AttributeError: 'RenderContextCrossSection' object has no attribute 'get_solid_manifold'
```

**Impact:** An ordinary profile transformation fails before extrusion.

**Required correction:** Provide a CrossSection bounds path and dimension-appropriate scale calculation while retaining existing 3D behavior.

**Closure test:** Assert volume 4 for the example. Cover translated/rotated profiles, two-component requested sizes, and automatic scaling.

### [P2-7] Disabling a 2D transformation returns an empty 3D context and makes union order significant

**Location:** `m3dapi.py:695–696`, dimension-fixed transformation checks at `1576–1617`, and first-child class selection at `1092–1097`.

**Invariant and owner:** Skipping a 2D subtree must not change the dimensional type of its surrounding operation or make otherwise equivalent unions depend on child order.

**Reproduction:**

```python
disabled = p.Square(1).translate([2, 0, 0]).add_modifier(p.DISABLE)
solid(p.Union()(disabled, p.Square(1)).linear_extrude(height=1))
```

Observed: `ValueError: All solid objects must be manifolds`.

Putting the enabled square first succeeds with volume approximately 1. The disabled Translate is checked as Manifold and returns an empty `RenderContextManifold`; `_union` then selects that class from the first operand.

**Impact:** Disabling a profile subtree can break unrelated enabled geometry solely because of child order.

**Required correction:** Preserve dimensional type for skipped dimension-preserving operations, or represent skipped operands neutrally and choose a concrete dimension from meaningful operands.

**Closure test:** Both operand orders must yield volume 1. Repeat for disabled Rotate, Scale, Color, and other dimension-preserving wrappers around 2D nodes.

### [P2-8] Empty intermediates are indexed as though they contain solids

**Location:** `m3dapi.py:1117`, `1174`, `1369`, `1472`, and `1509`; related empty rotate-extrusion path at `1318–1320`.

**Invariant and owner:** A valid operation whose participating geometry has been disabled must propagate an empty result safely. Adapter reducers must not assume `solids[0]` exists.

**Reproduction:**

```python
solid(p.Projection()(
    p.Cube(1).add_modifier(p.DISABLE)
).linear_extrude(height=1))

solid(p.Intersection()(
    p.Cube(1).add_modifier(p.DISABLE),
    p.Cube(1).add_modifier(p.DISABLE),
))
```

Both raise `IndexError: tuple index out of range`.

Additional probes found `Offset(delta=1)()` raises the same exception, and empty Rotate_Extrude reaches a Manifold context lacking `get_bbox`.

**Impact:** Modifier-driven empty intermediate states crash rather than remaining composable empty geometry. These states arise through existing public operations.

**Required correction:** Define and implement empty-input handling before indexing reductions or requesting dimension-specific bounds. Preserve the output dimension required by projection/extrusion operations.

**Closure test:** The two exact disabled-geometry cases must return empty, successful results without indexing exceptions. Add empty-state coverage for fill, offset, linear extrusion, and rotate extrusion.

### [P2-9] Consolidating a transformed context applies its transform repeatedly

**Location:** `m3dapi.py:554–559`, `RenderContext.to_single_solid`.

**Invariant and owner:** Consolidation must preserve world-space geometry and be idempotent. Once a transform is baked into returned geometry, it must not remain pending.

**Reproduction:**

```python
context = p.Cube(1).translate([2, 0, 0]).renderObj(M3dRenderer())
context.get_solid_manifold().bounding_box()
context.to_single_solid().get_solid_manifold().bounding_box()
context.to_single_solid().to_single_solid().get_solid_manifold().bounding_box()
```

Observed X bounds: **[2, 3]**, then **[4, 5]**, then **[6, 7]**.

The method bakes transforms with `_apply_and_merge` but retains `self.transform_mat`.

**Impact:** Public context processing silently moves or rescales geometry, including geometry subsequently exported.

**Required correction:** Return an identity transform after baking, or consolidate in local coordinates without baking.

**Closure test:** Repeated consolidation must preserve bounds, volume, and STL vertex positions for translated, rotated, and scaled contexts, including shells.

### [P2-10] The recognized transparent color name becomes an invalid five-component color

**Location:** `m3dapi.py:174`, `1533–1542`, and `792–798`.

**Invariant and owner:** A recognized color-map entry must be normalized into the renderer's four-component RGBA representation.

**Reproduction:**

```python
solid(p.Color("transparent")(p.Cube(1)))
```

Observed: `ValueError: Color must be a 4-element array`.

`COLOUR_MAP["transparent"]` already contains RGBA, but the string branch appends another alpha component.

**Impact:** A specifically recognized color name cannot be rendered.

**Required correction:** Normalize RGB and RGBA map entries separately, retaining the transparent entry's zero alpha when no explicit override is supplied.

**Closure test:** Render `Color("transparent")` and assert valid geometry with alpha zero at the mesh/viewer boundary. Cover an explicit alpha override and ordinary RGB color names.

### [P2-11] Public context insertion methods always call the transform helper incorrectly

**Location:** `m3dapi.py:585–591`, `with_solid` and `with_shell`.

**Invariant and owner:** Public context insertion operations must return usable contexts while preserving existing geometry and applying transforms exactly once.

**Reproduction:**

```python
context = p.Cube(1).renderObj(M3dRenderer())
context.with_solid(m3d.Manifold.cube())
context.with_shell(m3d.Manifold.cube())
```

Both raise:

```text
TypeError: RenderContext._apply_transforms() missing 1 required positional argument: 'get_type_func'
```

The helper requires a getter and returns one tuple; both callers invoke it without an argument and attempt to unpack two results.

**Impact:** Both exposed insertion operations are unusable, including when callers process an extracted render context.

**Required correction:** Transform existing solid and shell collections using their respective getters and construct a context with a consistent transform ownership convention.

**Closure test:** Insert a disjoint solid and a shell into an already translated context. Assert existing bounds remain correct, the inserted solid participates in solid volume, the shell remains separate, and neither insertion mutates the original context.

### [P3-1] Public Color documentation advertises hexadecimal strings that this backend rejects

**Location:** `base.py:1398–1402`; `m3dapi.py:1533–1536`.

**Invariant and owner:** Public model documentation must accurately describe backend-supported inputs.

**Reproduction:**

```python
solid(p.Color("#ff0000")(p.Cube(1)))
solid(p.Color("#f00")(p.Cube(1)))
```

Both raise `ValueError: Invalid color: ...`, although Color's public docstring explicitly advertises `#RRGGBB` and variants.

**Impact:** A modeller following the public API documentation encounters an unexplained backend capability difference.

**Required correction:** Either support the advertised forms or document the Manifold limitation explicitly and identify supported RGB/RGBA vector alternatives. New parser functionality is not a prerequisite if the public limitation is made accurate.

**Closure test:** Verify the documentation's backend distinction, or test supported hexadecimal forms against equivalent vector colors if implementation support is added.

## 2. Invariant analysis

The following attacks did **not** reveal defects:

- **Basic first-use/export route:** README's Boolean model generated successfully and exported a readable nonempty STL in automatically cleaned temporary storage.
- **Existing regression contract:** All 87 headless tests passed, including the original 17-context gallery, its status/finite-property checks, and STL volume round trips.
- **Model mutation and snapshot ownership:** Rendering a unit cube, changing its size to 2, and rendering again with the same renderer produced volumes 1 and 8. The original rendered context retained volume 1 and unchanged mesh data.
- **Quality mutation:** Changing a reused Sphere's `_fn` from 16 to 64 produced 128 versus 2,048 triangles; the earlier manifold remained at 128 triangles.
- **Malformed mesh failure:** Removing a cube triangle caused `ManifoldError: Not manifold`. Input vertex/index arrays remained unchanged. Without SHOW_ONLY, the same renderer subsequently rendered a valid cube correctly, and a previous valid context remained intact.
- **Viewer ownership:** Mutating `Model.from_manifold(solid).data` did not alter the source manifold's vertex properties.
- **3D modifier ownership:** Rendering a DEBUG cube did not modify a previously rendered cube's properties. A TRANSPARENT cube became a shell of volume 1 with zero solid volume; a DEBUG cube retained solid volume 1.
- **Manifold 4 property conversion:** Existing tests confirmed RGBA survives backend rotations, normals remain unit length, and viewer conversion preserves the established XYZ/RGBA/normals layout.
- **Mesh ingestion compatibility:** Existing tests passed for legacy colors, both run-transform layouts, explicit simplification, and degenerate-triangle removal.

Cache machinery was inspected. No production cache population call was identified, so an unused cache implementation defect was not elevated into a demonstrated stale-render finding.

No concurrency, cancellation, persistent-state, or GUI lifecycle guarantees were invented. The failures reported here are reachable through sequential public calls.

## 3. Risks and next action

The passing gallery establishes useful compatibility coverage but does not establish correctness for nested union operands, multi-child reductions, modifier-driven emptiness, renderer reuse after SHOW_ONLY, or public context consolidation. Several failures return successful backend status and incorrect geometry, so checking status alone cannot close them.

This review did not rebuild distributions, install dependencies, launch a viewer, or validate other operating systems. Those actions were outside the permitted read-only procedure. Float32 precision limitations and deferred advanced backend operations remain documented limitations, not blockers added by this review.

**Next action:** Remediate P2-1 through P2-11 in the adapter, add the specified focused regression coverage, and submit a new frozen tuple for independent re-verification. Preserve the legacy source, live experiments, and publication prohibition.
