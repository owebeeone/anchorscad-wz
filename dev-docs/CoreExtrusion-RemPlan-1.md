# Core extrusion review and regression plan

**NO-GO for the existing implementation.** Both reviews evaluated the production baseline at `fa3f92e47ce90bda4886a673ca6538f1e0c3fb0a`. No correction has been attempted. The operator asked for tests first. This document records proposed remedies for the next decision. It does not authorize implementation or release.

[Code report](CoreExtrusion-ReviewCode.md) and [State report](CoreExtrusion-ReviewState.md) each contain seven P2 findings. Both independently identified the offset argument and multi-contour modifier bypass. These two pairs share roots. All twelve distinct issues are supported by existing behavior and executable reproductions. No external component changes required by the evidence. No third architectural root was classified by either reviewer.

## Dispositions

C and S refer to Code and State P2 IDs respectively. All remain open. The final column names the primary closure check in [extrusion_geometry_test.py](../anchorscad-core/tests/extrusion_geometry_test.py). Rerun original report probes as well as these tests before accepting corrections.

| IDs | Required behavior and proposed local change | Closure test |
|---|---|---|
| S1 | Compare endpoint distance to tolerance so a real corner survives cancellation. | test_closure_does_not_cancel_xy |
| S2 | Key cleanup by tolerance or recompute. Both call orders must match independent cleanup. | test_cleanup_tolerance_is_per_call |
| S3 | Retain modifier and reversal when transforming a path. | test_identity_keeps_trim_and_reversal |
| S4 | Keep per-point operation data aligned when reversing traversal. | test_point_metadata_matches_traversal |
| S5 | Consume the supplied direction vector and preserve translated samples. | test_segment_direction_is_translation_invariant |
| C1, S6 | Use the installed offset interface across all three calls. Check expansion and contraction, including the flexible paths. Confirm compatibility against declared dependencies before selecting a dispatch rule. | test_mitre_offset, with test_flex_round_offset and test_flex_contraction |
| C2, S7 | Apply clipping and offsets to the complete material section. Do not silently ignore modifiers. | test_trim_multiple_contours and test_offset_contracts_hole |
| C3 | Orient final faces with the sweep direction and nesting in mind. Retain signed volume. | test_single_outline |
| C4 | Canonicalize repeated endpoints and map only indices within each layer. | test_closed_hollow_profile, polyhedron implicit and explicit |
| C5 | Supply coordinates and index paths separately to the native revolution. | test_closed_hollow_profile, native revolution |
| C6 | Preserve holes when building solids. A nested cavity must stay empty. | test_closed_hollow_profile, polyhedron explicit revolution |
| C7 | Represent the empty intersection without an open face. | test_cut_plane_intersection |

## Additional coverage and ordering

The four-island clipping case supplied before review shows a separate producer/consumer mismatch. Cleanup can return a sequence of independent coordinate arrays, while other paths return a coordinate array and indexed contours. Linear native dispatch unpacks each array as a positional argument, rotation mixes arrays and indices, and the polyhedron builder tests a NumPy array for truth. Use test_clipped_islands as the end-to-end check for all four routes, alongside test_clipping_geometry_before_extrusion. This is owner evidence beyond the twelve reviewer roots.

Prefer consistent contour handling at the existing Core boundary and preserve documented callers. First establish cleanup and metadata invariants, then check modifier handling and layer construction, then orientation, nesting and cuts. Keep corrections consolidated for re-review. Do not regenerate goldens to mask failures. Check split and erased offsets after unblocking the offset calls. Flexible helpers return one ring today. The behavior for multiple results needs an explicit decision before changing that API. The existing arc-offset golden differs after a keyword-only experiment and needs geometric investigation before any replacement.

No correction is closed by a failing test. Once implementation is authorized, rerun the full Core suite, compare the prior baseline and independently re-review original counterexamples under review-loop step 5.5. No production remediation rounds used.
