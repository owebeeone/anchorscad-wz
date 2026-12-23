# AnchorSCAD shared model inventory

**Applied locally.** Core now owns the shared models. All 83 overlapping files were removed from AnchorSCAD in the same change. The two shared parents, `cases` and `homewares`, now use namespace directories without package markers in either distribution. The inventory below records the original layout. Links to the former AnchorSCAD copies point to the pre-cleanup commit.

## Scope

The local workzone contains 118 Core and 184 Models files under `src/anchorscad_models`. There are 219 distinct paths, including 35 unique to Core and 101 unique to Models. The latter include the misnamed `quilting/going_dotty,py`. The 26 untracked Python files under `basic.old` and `fastners.old` and bytecode caches are excluded. Keep those archives out of both packages.

Of 83 overlapping files, 68 are byte-identical (32 empty package markers and 36 other modules). All shared files match their respective commits after newline normalization. The [file inventory](ModelOwnership.csv) lists every active path with working-copy hashes. The two uncommitted quilting edits and the Core banister bracket edit are unique to their own repositories.

Compared [Core be89890](https://github.com/owebeeone/anchorscad-core/tree/be898903039facd4d406c3abed1c55c5d335108e) and [Models 6de371e](https://github.com/owebeeone/anchorscad/tree/6de371e2ac5a1cc0db6f0feca4f670d2a82d7dd8) against shared ancestor `10412a7ef8ea19bd68c19adca828fac2c82428fa`.

## Decisions for the 15 differences

The middle column records which side changed since the common ancestor. The final column records the merge plan. Verification and refinements follow below.

| Module | History | Proposed resolution and checks |
|---|---|---|
| [cases/outline_tools.py](../anchorscad-core/src/anchorscad_models/cases/outline_tools.py) Â· [Models](https://github.com/owebeeone/anchorscad/blob/6de371e2ac5a1cc0db6f0feca4f670d2a82d7dd8/src/anchorscad_models/cases/outline_tools.py) | Models only | Port the mounting-hole height correction from depth * 2 * DELTA to depth * 2 + DELTA. Verify through-cuts in Pi and ESP32 cases. |
| [cases/rpi/rpi3.py](../anchorscad-core/src/anchorscad_models/cases/rpi/rpi3.py) Â· [Models](https://github.com/owebeeone/anchorscad/blob/6de371e2ac5a1cc0db6f0feca4f670d2a82d7dd8/src/anchorscad_models/cases/rpi/rpi3.py) | Core only | Keep Coreâ€™s all-output module default. Models retained the older write-only setting. |
| [cases/rpi/rpi4_outline.py](../anchorscad-core/src/anchorscad_models/cases/rpi/rpi4_outline.py) Â· [Models](https://github.com/owebeeone/anchorscad/blob/6de371e2ac5a1cc0db6f0feca4f670d2a82d7dd8/src/anchorscad_models/cases/rpi/rpi4_outline.py) | Core only | Keep Coreâ€™s ModuleDefault import and all-output setting. |
| [cases/rpi/rpi5.py](../anchorscad-core/src/anchorscad_models/cases/rpi/rpi5.py) Â· [Models](https://github.com/owebeeone/anchorscad/blob/6de371e2ac5a1cc0db6f0feca4f670d2a82d7dd8/src/anchorscad_models/cases/rpi/rpi5.py) | Core only | Keep RaspberryPi5WithSSD, its support anchors and default, top and bottom examples. Exercise its base screw option after merging the case and screw helpers. |
| [cases/rpi/rpi_case.py](../anchorscad-core/src/anchorscad_models/cases/rpi/rpi_case.py) Â· [Models](https://github.com/owebeeone/anchorscad/blob/6de371e2ac5a1cc0db6f0feca4f670d2a82d7dd8/src/anchorscad_models/cases/rpi/rpi_case.py) | Both changed | Bring in the optional base-mount holes, M2.5 screw node, bevel parameter and all-output default. Keep Coreâ€™s typed shell node and early fn/fa/fs declarations. Avoid duplicate fields. Verify regular and SSD cases, mounts on/off, both halves and all supports. |
| [components/led/cylindical_led.py](../anchorscad-core/src/anchorscad_models/components/led/cylindical_led.py) Â· [Models](https://github.com/owebeeone/anchorscad/blob/6de371e2ac5a1cc0db6f0feca4f670d2a82d7dd8/src/anchorscad_models/components/led/cylindical_led.py) | Core only | Retain Coreâ€™s explicit reversed winding. Verify LED surface normals and a valid solid. |
| [components/switches/tactile_tl1105.py](../anchorscad-core/src/anchorscad_models/components/switches/tactile_tl1105.py) Â· [Models](https://github.com/owebeeone/anchorscad/blob/6de371e2ac5a1cc0db6f0feca4f670d2a82d7dd8/src/anchorscad_models/components/switches/tactile_tl1105.py) | Models only | Equivalent lead-hole anchors written two ways. Keep Coreâ€™s generated tuple. Check leads 1 and 2, end positions and scale 0.3. |
| [components/switches/toggle.py](../anchorscad-core/src/anchorscad_models/components/switches/toggle.py) Â· [Models](https://github.com/owebeeone/anchorscad/blob/6de371e2ac5a1cc0db6f0feca4f670d2a82d7dd8/src/anchorscad_models/components/switches/toggle.py) | Both added | Keep Coreâ€™s large rocker-switch example and preserve the Models STL output option. Recommend STL enabled by default with explicit opt-out. Check both example sizes. |
| [gridfinity/simple_grid_box.py](../anchorscad-core/src/anchorscad_models/gridfinity/simple_grid_box.py) Â· [Models](https://github.com/owebeeone/anchorscad/blob/6de371e2ac5a1cc0db6f0feca4f670d2a82d7dd8/src/anchorscad_models/gridfinity/simple_grid_box.py) | Models only | Add the ice_cubes example (3 by 7) without replacing the existing examples. |
| [grille/round/CurlySpokes.py](../anchorscad-core/src/anchorscad_models/grille/round/CurlySpokes.py) Â· [Models](https://github.com/owebeeone/anchorscad/blob/6de371e2ac5a1cc0db6f0feca4f670d2a82d7dd8/src/anchorscad_models/grille/round/CurlySpokes.py) | Both changed | Equivalent Python syntax trees. Keep Coreâ€™s existing early fn field and formatting. |
| [homewares/curtain_end.py](../anchorscad-core/src/anchorscad_models/homewares/curtain_end.py) Â· [Models](https://github.com/owebeeone/anchorscad/blob/6de371e2ac5a1cc0db6f0feca4f670d2a82d7dd8/src/anchorscad_models/homewares/curtain_end.py) | Both changed | PathBuilder defaults to reverse=False. Retain Coreâ€™s explicit winding and 128 facets by default. Add a 64-facet example to preserve the Models preview choice. |
| [screws/CountersunkScrew.py](../anchorscad-core/src/anchorscad_models/screws/CountersunkScrew.py) Â· [Models](https://github.com/owebeeone/anchorscad/blob/6de371e2ac5a1cc0db6f0feca4f670d2a82d7dd8/src/anchorscad_models/screws/CountersunkScrew.py) | Models only | Port the top anchor, its example and the zero-length tap cage guard. Models forces use_polyhedrons=False. Verify the two render paths before making that override unconditional. Check full-through and tapped holes. |
| [screws/dims.py](../anchorscad-core/src/anchorscad_models/screws/dims.py) Â· [Models](https://github.com/owebeeone/anchorscad/blob/6de371e2ac5a1cc0db6f0feca4f670d2a82d7dd8/src/anchorscad_models/screws/dims.py) | Both changed | Add M2.5 shaft and 9g-a head and shaft dimensions. Preserve 9g and all other existing entries. Test screw and sluice examples with the matching CountersunkScrew implementation. |
| [tools/funnel/ResinFilterFunnel.py](../anchorscad-core/src/anchorscad_models/tools/funnel/ResinFilterFunnel.py) Â· [Models](https://github.com/owebeeone/anchorscad/blob/6de371e2ac5a1cc0db6f0feca4f670d2a82d7dd8/src/anchorscad_models/tools/funnel/ResinFilterFunnel.py) | Both changed | Keep Coreâ€™s single early fn field. Models repeats it. Verify the funnel and ConePipe still construct. |
| [vent/fan/fan_vent.py](../anchorscad-core/src/anchorscad_models/vent/fan/fan_vent.py) Â· [Models](https://github.com/owebeeone/anchorscad/blob/6de371e2ac5a1cc0db6f0feca4f670d2a82d7dd8/src/anchorscad_models/vent/fan/fan_vent.py) | Models only | Port the ModuleDefault import and all-output setting. Check fan vent and Pi case imports. |

## Directory boundaries

These top-level folders contain only shared active files on the Models side. Counts include nested packages. The matching tracked files have been removed.

`belt` (2), `bendy` (2), `components` (22), `examples` (2), `fdm_tools` (2), `flaps` (2), `geometry` (3), `gridfinity` (2), `grille` (5), `hinges` (3), `multimaterial` (2), `screws` (8), `tools` (8), `tutorial` (3), `vent` (3).

Two trees require selective removal.

- **cases** â€” 12 shared files. Keep all five files under `cases/esp32_generic/` in Models. Move ownership of `outline_tools.py`, `generic/` and `rpi/` to Core.
- **homewares** â€” two shared files. Keep `citrus_juicer.py`, `coaster.py` and all three knife-block files in Models. Core retains `curtain_end.py`, `banister_bracket.py` and `leg_extension.py`.
- Both trees originally had empty `__init__.py` in each project. Coreâ€™s regular package can hide Models-only children in separate editable checkouts. Prefer shared namespace directories with no marker in either distribution for these two parents. Check imports in both installation orders without gallery path injection.

## Implementation and verification

- The eight merged modules and seven retained Core versions cover all 15 differences. Both native and polyhedron rendering worked for 9g-a screws, so Core retains its renderer choice. The incoming screw-head top anchor faces in the opposite direction from the old implicit cage anchor. The banister bracket and leg extension now request the cage top explicitly. Their original volumes match, including the split bracket.
- All 101 AnchorSCAD-only files retained their original bytes. The only changes among 35 Core-only files were those two explicit anchor references. The local banister work, quilting changes and archived model trees remain available. The draft wheel excludes archived directories.
- The installation tests found zero overlapping wheel paths, including case-insensitive comparisons. Both mixed packages imported in either editable search order. After separate pip and uv reinstall and uninstall trials, Core files still matched its wheel byte for byte and the Raspberry Pi SSD case constructed successfully.
- Python 3.12 with Matplotlib Agg passed 238 Core tests independently and 67 AnchorSCAD tests with both packages installed. The installed model sweep passed 424 cases, including all four sluice-bracket variants. The unfinished toy template and the local angled HookSpacer debug cut remain expected failures. The latter also returned zero volume before the merge. The bracket has two printable halves and an empty transparent cage.
- All 423 prior gallery examples under the model namespace remain discoverable, plus the large switch and curtain-end preview. A separate Pi 5 gallery run wrote 14 sets of PNG, STL and 3MF files with no failed modules. The existing full gallery was left intact.

## Release follow-up

The wheels under `artifacts/ownership-wheels` are local test builds using existing version numbers. Test these sources together. The published Core 0.3.0 lacks the merged models and namespace changes. Before publishing AnchorSCAD, release the revised Core, update the minimum dependency and lock in the draft AnchorSCAD packaging, and repeat installation tests with that published release. When upgrading an environment that previously had overlapping files, remove the old model distribution before reinstalling Core.
