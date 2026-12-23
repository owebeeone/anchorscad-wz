# Local AnchorSCAD Viewer

Run these commands from the workzone root in PowerShell. The current gallery is in `artifacts/gallery`. Only the server needs restarting after a reboot.

```powershell
./scripts/serve-model-gallery.ps1
```

Open [the local viewer](http://127.0.0.1:8765/). Filter modules by name, then pick a shape and example. For the cutaway, search for `button_body` and select `ButtonAssemblyTest`. Use PNG for the coloured preview or 3D (stl) to orbit. The server binds only to loopback. The launcher prints the process ID on startup.

## Regenerate the models

The workzone Python environment needs the editable libraries and Graphviz. The default backend uses Python OpenSCAD and Manifold. Only the alternative backend needs the OpenSCAD executable. Allow several GB of space. Close any other generator writing the same directory.

```powershell
.venv/Scripts/python.exe -X utf8 -B scripts/build-model-gallery.py
```

To generate meshes and coloured PNGs without the OpenSCAD executable, use the matching Core and Python OpenSCAD workzone checkouts. This example writes to a separate directory.

```powershell
.venv/Scripts/python.exe -B scripts/build-model-gallery.py --out artifacts/direct-gallery --match tutorial.operations
```

PNG output uses a windowless OpenGL bitmap on Windows and a hidden OpenGL viewer elsewhere. Add `--no-gen-png` for mesh-only generation without a display. Omit `--match tutorial.operations` for a full build. To serve the direct build separately, run `.venv/Scripts/python.exe scripts/build-gallery-viewer.py --gallery direct-gallery` and then `./scripts/serve-model-gallery.ps1 -Gallery direct-gallery -Port 8766`. Use `--mesh-backend openscad` for models requiring unsupported operations.

The script calls Core's `anchorscad.runner.anchorscad_runner.AnchorScadRunner.run_module` for the current model checkout and additional Core modules. Core owns shared models, including the Raspberry Pi 5 SSD case. Each module is loaded once through the shared Python namespace. Duplicate module paths are errors. Rebuild the full gallery after changing ownership. Archived .old directories are excluded. The unfinished steinmanzachary template cannot load and is reported in the generation log. A reference-only shape can have a PNG without a printable mesh.

For a small refresh, add `--match button_body` to merge matching modules into the existing index. A full rebuild replaces the index in batches. Refresh the browser after generation. Files from removed examples may remain unlinked in the output folder.

## Rebuild the React UI

The builder uses the anchorscad-viewer GWZ member by default. It runs npm ci in a temporary copy with the viewer dependency lock, builds the UI and copies it into the local gallery. Grip React comes from npm. The viewer prefers the local Python source that produced the render. The anchorscad-browser member is a separate static deployment snapshot and is left unchanged.

```powershell
.venv/Scripts/python.exe -B scripts/build-gallery-viewer.py
```

Keep this gallery local. It contains workzone source copies, logs and intermediate files.
