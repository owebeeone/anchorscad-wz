# Carrying wyred part paths into AnchorSCAD

A note from the AnchorSCAD side to whoever is working on wyred, written 26 December 2026.
Please answer the questions first. Nothing here is approved to build until Gianni says so.

## Background

AnchorSCAD now has component labels (`.component(...)`, `ad.Component`, `ad.Ontology`), on
the Windows PC only until they are pushed. See "Components" in
`anchorscad-core/docs/multi_material.md`. How they work:

- Each shape can carry one flat component ID. Setting a different ID inside a component is
  an error. Material stays separate and flat.
- The ID is meant to be wyred's part path, such as `core/chip/decouple/IOVDD_10`. The printed
  label (`C6`) is carried as data, for people to see and search for.
- An optional DAG (type, purpose, net and so on) comes from wyred as plain data keyed by
  those paths. AnchorSCAD writes it to 3MF and GLB files, and only checks that it has no loops.
- The aim: find `C6` or all test pads, select everything under `core/chip`, and later click
  a part to reach its wyred source.

## What was found

Read from the `EasyduinoRP2040` build in `wyred-3d/build/from-source` on 26 December 2026.
Nothing was changed.

| File | Label | Path | Pad nets |
|---|---|---|---|
| `EasyduinoRP2040.layout.json` | `designator` | `role` | Yes |
| `EasyduinoRP2040.kicad_pcb` | `Reference` | **Missing** | Yes |
| `EasyduinoRP2040.scene.json` | `id` and `ref` | **Missing** | Yes |

- `wyred_kicad/boardbuild.py` sets only the reference and value (lines 341-342).
- KiCad boards can hold custom fields: `RP2040_outer_layers.kicad_pcb` has `LCSC`.

## Proposal

1. Write the path into each KiCad footprint as a custom field, for example `wyred_path`.
2. Copy it into `scene.json` as a new `path` beside `ref`. Leave it out for boards that
   didn't come from wyred.
3. `wyred_3d` uses it as the AnchorSCAD component ID. Without a path,
   it falls back to the label.

`*.numbers.json` could be a stopgap, but it goes wrong if the board is renumbered in KiCad.

## Questions

Please write the answers under each question.

1. Is the path left out of the KiCad board on purpose, or already planned? The layout parts
   have a `fields` entry, empty in the two parts looked at: is that meant for this?
2. Would the field survive the whole process, including routing and a person saving the
   board in KiCad?
3. Would adding `path` need a new scene format version (now `wyred.board-scene/2`)?
4. Does wyred record the source file and line for each part? If not, how hard is it?
5. Which types and purposes does wyred already know per part (`kind`, `l1_role`,
   `for_demand`), and could it output them as a DAG keyed by path?
6. Nets and tracks: is the net name a lasting identity, as the path is for parts?
7. `WyredBoardViewerWishList.md` puts clicking pads and going to source in a separate wyred
   viewer, because AnchorSCAD doesn't know about pins. With component IDs and the DAG,
   would you still split it that way?
