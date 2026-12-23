# AnchorSCAD workzone

The development environment uses nine editable Python members with Python
3.12.11 and manifold3d 4.0.0. They are `pythonopenscad`, `anchorscad-linear`,
`datatrees`, `xdatatrees`, `anchorscad-3mf`, `anchorscad-test-tools`,
`anchorscad-utils`, `anchorscad-core` and `anchorscad`. Other dependencies come from published packages.

Two additional GWZ members provide the React UI (`anchorscad-viewer`) and the static deployment snapshot (`anchorscad-browser`). See [the local gallery guide](scripts/model-gallery.md) for generation, build and startup commands.

From PowerShell in this directory, with `uv` available:

```powershell
./scripts/setup-pythonopenscad.ps1
```

The script creates `.venv`, installs the exact published versions recorded in
`requirements-pythonopenscad.txt` plus the editable members, and runs verification.
Verification checks local imports and runs Test Tools, Utils, Linear, DataTrees,
XDataTrees and AnchorSCAD 3MF tests before the Python OpenSCAD suite.
The previous migration baseline hashes are in `migration-dependencies-sha256.json`; legacy tracked
content and explicitly preserved untracked experiments were copied with byte
parity. Unfinished experiments remain uncommitted and are not automatically
included in release candidates.
No activation is needed. To rerun checks without installing:

```powershell
./.venv/Scripts/python.exe scripts/verify-workzone.py
```

Use `./.venv/Scripts/python.exe` to run your own models. Verification checks that
imports resolve under this workzone and that Manifold's major version is 4.
It collects both `*_test.py` and `test_*.py` (the member's original pytest.ini
collects only the former), excluding only the window-creating
`test_viewer_creation`. Viewer bounding-box, data conversion, and model tests
run without opening a window. Tests run in the ignored artifacts directory so
example output cannot overwrite the migrated `my_model.scad`.

Results are written to `artifacts/pythonopenscad/`: `pytest.xml`,
`verification.json`, `boolean-model.scad`, and `boolean-model.stl`.
The smoke model is a rotated and translated block with a cylindrical hole.
Checks include analytic volume, successful Manifold status, STL round-trip
volume, and generated SCAD content. Regression tests also exercise primitives,
boolean union/difference/intersection, scaling, extrusion, polygon construction,
offsetting, partial revolve, projection, colors, normals and alpha.

## Migration and compatibility

The member was cloned locally using `gwz repo clone` from
`C:/Users/gianni/git/anchorscad-dev/pythonopenscad`, preserving its Git history
at `c51d2289ccffa305f269f8afe27ff565ed904ef1` on `master`. Origin was restored
to `git@github.com:owebeeone/pythonopenscad.git`, then recorded with
`gwz repo sync`. No fetch, pull, rebase, source edits, commit, push or release
was performed. The root's existing staged bootstrap files remain staged.

All 163 tracked and explicitly preserved untracked source files were checked
byte-for-byte before compatibility edits. `migration-source-sha256.json` records
those baseline hashes. The local `Polygon.check_valid` addition remains;
`src/pythonopenscad/m3d_util.py` (including its unfinished helper) and
`my_model.scad` were copied unchanged. The source submodule's `.git` pointer
was not copied: this member has its own repository metadata.
Unmodified tracked text follows the new checkout's LF convention; the byte
hashes record the legacy files before that newline normalization.

Manifold 4 initially produced three failures in the existing headless suite.
Compatibility fixes follow the upstream
[v4 migration guide](https://github.com/elalish/manifold/blob/v4.0.0/docs/migrating.md):

- Use `quality` for sphere, cylinder, and offset calls; remove `FillRule.Positive`
  because positive fill is now the constructor behavior.
- Replace the removed mesh tolerance argument with explicit simplification.
- Keep normals in Manifold's first three property channels and put RGBA after
  them. Convert to the existing viewer layout at the viewer boundary.
- Use parameterless `calculate_normals()` and retain projection simplification.
- Require Manifold 4 in pyproject.toml and refresh the previously stale uv.lock.

The analytic smoke check also exposed the existing `_fn`/`_fa`/`_fs` lookup
bug: the renderer looked for attributes without their leading underscore.
The lookup now honors per-object and global fragmentation values.

Validated result: **81 tests passed, 1 GUI test deselected** on manifold3d
**4.0.0**, with a 272-triangle STL of volume **3717.7106358508654**.
An existing PyOpenGL configuration warning remains. Native OpenSCAD execution
was not tested; SCAD generation and direct Manifold mesh export require neither
the native OpenSCAD executable nor an interactive window.

## Interactive viewer

To open the block with a cylindrical hole in the native interactive viewer:

```powershell
./.venv/Scripts/python.exe scripts/view-pythonopenscad.py --view --solids
```

Left-drag rotates, right-drag pans, and the mouse wheel zooms. Press `R` to
reset the camera, `W` for wireframe, or `Esc` to close. The Windows runtime
uses the published `pyopengl-glut-binaries` package, installed through the
PyOpenGL `glut` extra. The viewer has now been visually verified rendering
the 272-triangle model on OpenGL 4.6 using VAO and shaders with Manifold 4.0.0.
The user confirmed seeing it running and intentionally closed the window.

The original comprehensive conversion gallery is
`pythonopenscad/examples/primitive_viewer_example.py`, in
`PrimitiveCreator.create_primitive_models()`. To open it in the native viewer:

```powershell
./.venv/Scripts/python.exe scripts/view-primitive-gallery.py
```

Its model definitions are unchanged; the example's viewer import now points
to the working GLUT viewer instead of the experimental Qt viewer. The gallery
exercises hulls, text, primitives, booleans, twisted/scaled and revolved
extrusions, polygons with holes, projection and cut, offset, fill, colors, debug
and transparent geometry. All 17 contexts returned successful Manifold status
on 4.0.0; the full gallery contains 19,004 triangles including shells.
It was visually verified in the interactive viewer. The launcher writes
`artifacts/pythonopenscad/primitive-gallery.png`; launch output can be saved
to `artifacts/pythonopenscad/primitive-gallery.log`.

For workspace review and staging, use `gwz status`, `gwz diff` and `gwz add`.
Use GWZ commands for membership changes; do not edit `gwz.conf/` by hand.
The managed lock still points to the original member commit; compatibility
work and copied local changes are intentionally uncommitted for review.
