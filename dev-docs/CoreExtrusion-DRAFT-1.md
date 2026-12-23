# Core extrusion baseline · DRAFT
Operator directive, verbatim

> All right, let's run a review loop on the extrusion code in AnchorSCAD Core and get some proper regression tests in place before we start fixing it.

Dual independent review of current behavior before any fixes. Judge production correctness, including path construction, contour cleanup, offsets, linear and rotational extrusion, native and polyhedron generation, related flexible extrusion and cut-plane paths. Evaluate the actual geometry and error behavior of supported inputs. Compare to the source profile and transforms, including material versus void, topology, orientation and components. Separate representation differences from geometry loss. Check reachable behavior against the installed Python OpenSCAD and Manifold. Unsupported functionality is not a blocker without evidence of a contract or failure. The owner will add tests separately against this frozen production source. No implementation changes or acceptance of corrected code in this phase.

Snapshot of Core 488c95965e9df5c86ca6fcb1de44c0154947ef29 plus the migrated extrusion edits, planes helper and its tests. Unrelated model edits, generated files and local experiments excluded. Reference environment is the workzone Python 3.12, Manifold 4.0.0, Python OpenSCAD bd352fb806959f1b1de39b8bcb9b062d0e8b88df, DataTrees e271ad5e9f0c0b13ebd1ca0c153c16c74b20f899, Linear f86e10256df41029a744747ce766fb57b615d605. Only the isolated review snapshot receives a local checkpoint. Workspace AGENTS.md and AGENTS_GWZ.md apply. No changes to legacy, production, dependencies, configuration or publishing. Reports and closure plan under workzone dev-docs. The reviewed baseline stays frozen.

## Remediation 1 amendment superseding the initial tests-only restriction

Operator directive

> All right, let's go ahead and fix the extrusion issues in AnchorSCAD Core and run the review loop again.

Only Core extrusion production and its tests, including the HTML fixture's moved source line references, are editable. Dependencies, unrelated core.py, graph numbering, model library and release operations are out of scope. Judge the full extrusion implementation against the initial requirements and [merged dispositions](CoreExtrusion-RemPlan-1.md). All original probes remain required. No user API freeze or publication. Geometry parity concerns material, winding, transforms, voids and component preservation rather than incidental vertex numbering.

Changes include a shared contour path across native, polyhedron and flexible sweeps, connected components with subtracted holes, signed winding, offset calls, fail-closed single-ring flexible offset helpers, valid empty cuts, transformation and cleanup fixes. The geometry suite has 97 cases. The legacy native golden now explicitly exercises native rotation. Clipping comparisons allow cyclic shifts and disconnected ordering while preserving winding. The unit-radius offset test reconstructs round joins geometrically. Verify these changes and the four-island case in addition to the original counterexamples.
