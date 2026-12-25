# AnchorSCAD plan

Status: **draft, order not decided**. Started 25 December 2026. Nothing here is urgent.

This is the working list of gaps in AnchorSCAD and its viewers. "Today" describes
what the code already does. Tick items off as they land.

## 1. Web viewer and published gallery

Replace the old React viewer with one based on Gryth for React, then publish it
with freshly built models.

**Today.** `anchorscad-viewer` is a React app using Grip React. It shows STL and
3MF, PNG, graphs, paths and source with GitHub links. `anchorscad-browser` holds the
static site, about 980 MB of generated files. Those models predate 3MF export from
Python OpenSCAD.

- [ ] Rebuild all models with the current Core, Python OpenSCAD and 3MF export.
- [ ] Add examples that show what profiled extrusions can do. Core has two in
      [profiled_extrusions.py](../anchorscad-core/docs/profiled_extrusions.py), but
      no gallery model uses them yet.
- [ ] Rebuild the viewer on the React Gryth in the `chopstitch-wz` workspace
      (`gryth-ui`, package `@grythjs/desktop`).
- [ ] Make the layout responsive, collapsing to a single tab on a phone. Gryth
      already does this, so the viewer only declares its layouts (see below).
- [ ] Publish the result through `anchorscad-browser`.

**To find out**

- How to consume `@grythjs/desktop`. It is currently a private workspace package.
- Whether the site still needs STL alongside 3MF, given its size.

**Responsive layout, from Gryth**

The code is in `gryth-ui` on `main`, under `packages/desktop/src/responsive/`, added
7 November 2026. Its design is in `dev-docs/ResponsiveLayoutsAndTouch.md` there.

- An app declares layouts, each with a minimum width. Gryth picks one from the
  space available, not from the type of device. Chopstitch uses single (0 px), dual
  (700 px) and wide (1100 px), declared in `chopstitch-ui/src/desk.ts`.
- Tools stay mounted when the layout changes, so input and focus survive rotating a
  phone. Each layout remembers the user's own arrangement.
- For the AnchorSCAD viewer, a likely start is one tab on a phone, model plus
  details at medium width, and model list, model and details when wide.
- Its record says touch dragging and physical phones were not fully tested. Test
  orbit and pinch zoom on a real phone early.

## 2. Core improvements

Smooth out the parts of `anchorscad-core` that feel clunky.

- [ ] List the clunky parts. **Gianni to supply.**
- [ ] Decide which of them change model output or the public API.

## 3. Paths and parameters in the desktop viewer

Bring the inspection tools that exist only as generated web pages into the desktop
viewer in `anchorscad`.

**Today.** Core writes two HTML pages per example. One is an interactive SVG of the
model's paths. The other lists the parameters used. The desktop viewer shows neither.

- [ ] Check that the existing path view still works in the web viewer: click a path
      to see its name, the position along it and its source, with a link to GitHub.
- [ ] Show paths in a native desktop panel. Clicking one opens its source line.
- [ ] Show the parameters used to build the selected part.
- [ ] Edit parameters and rebuild the model with the new values.

**To decide**

- Where changed values live: a temporary preview, a saved variant or the source file.
- What data Core should export so that desktop and web can share it instead of HTML.

## 4. From viewer to editor

Make the desktop app a place to write models, in the spirit of OpenSCAD but with
Python and modular Gryth tools.

**Today.** The app opens and reloads Python models but cannot show or edit source.
The [vision](../anchorscad/dev-docs/DesktopViewer-Vision.md) and
[requirements](../anchorscad/dev-docs/DesktopViewer-Requirements.md) already describe
an authoring workspace. Extend those rather than starting a new specification.

- [ ] Show the source of the current model.
- [ ] Edit and save Python files, then rebuild.
- [ ] Add a file browser.
- [ ] Show build errors at the relevant source line.
- [ ] Keep each tool a separate plugin. Viewing a file should stay simple.

## 5. Small desktop viewer improvements

Self-contained items that can be done at any time.

- [ ] Fling to spin. When the mouse is released while rotating a model, it keeps
      spinning and slows to a stop. Clicking stops it.
- [ ] Open a PyRolyze TTY terminal with its working directory set to the folder
      containing the current model's source file.

## Suggested order

A starting point for discussion.

1. **Core improvements (2).** Changes to model output would otherwise force a second
   gallery rebuild.
2. **Shared path and parameter data, then the desktop panels (3).** The web viewer
   can use the same data.
3. **Source view and editor (4).** Path links need somewhere to open, so the
   read-only source view could move into step 2.
4. **Models, web viewer and publishing (1).** Extrusion examples can be written at
   any time. Rebuild and publish once the output format has settled.

The main alternative is to move the web viewer first, since the published site is
the oldest part and the most public.
