# Manifold4 Renderer — Remediation plan 2

Status: **NO-GO at 3a9c913a70cd7217b2425756f7b0990410fd5608**. Second and final ordinary remediation round under review-loop. No release acceptance or publication.

## Evidence and authority

User's release readiness and full Manifold renderer review directives remain controlling. Read original release/remediation DRAFTs, RemPlan-1 and the two newly filed reports:
- Manifold4-Renderer-ReviewCode-1.md
- Manifold4-Renderer-ReviewState-1.md

Reports are verbatim. Both fresh replacement reviewers verified original counterexamples corrected. Code retains the broader M8 empty-dimension invariant open. State closes its enumerated originals while identifying extensions. These descriptions agree on reachable remaining failures.

Neither axis identified any new architectural root cause. Adopt their explicit classification: the current issues are local constructor/checker, reducer dimensional inference, extrusion algorithm and metadata omissions at existing boundaries. The third-architectural-root stop trigger has not fired; this plan does not authorize unrelated redesign.

## Lane-owner disposition and one-patch map

| Root | Report IDs | Disposition and exact closure |
|---|---|---|
| N1 Direct disabled root | Code-1 P2-11; State-1 P2-12 | Fix generic skipped-result construction and retain concrete contexts for fixed-output nodes. Directly render disabled Cube/Sphere, Union/Translate/Rotate/Scale/Color wrappers and linear/revolve extrusion. Include planar wrapper, extraction/export where appropriate and subsequent enabled cube with same renderer. Must be successful empty output, not a constructor exception. |
| N2 Nested empty dimension | Code-1 continuing P2-8; State-1 P2-13 | Finish M8/M10 inference consistently in Hull/Difference and relevant reducers without dropping operand position. Test enabled Union and Translate around only disabled descendants, both child orders. Hull volume1 both orders; Difference empty-left volume0, empty-right volume1; successful output dimension and same behavior after transform/group nesting. |
| N3 DEBUG geometric invariance | Code-1 P2-12 | Generate unified solid geometry once; transfer highlight attributes without independently extruding planar partitions. Exact overlapping-square reproduction with twist90/slices3/height3 must have zero directional differences from plain/external DEBUG output, matching bounds and STL geometry. Cover twist0/90/180, finite slices, taper/scale and transformed profiles while retaining appropriate alpha intent. Background remains separate shells. Do not enforce exact preview color seams by changing modeled topology/volume. If vertex-attribute interpolation at a boundary is necessary, state policy and test; do not silently alter solid for preview styling. |
| N4 Planar hull highlight | State-1 P3-2 | Bounded nonblocking metadata omission. Preserve appropriate transformed DEBUG regions through identity/planar hull. Identity DEBUG square extruded alpha0.5, transformed and mixed normal/debug regions not indiscriminately tinted. |

N1/N2 independently converged across reviewers. N3 is a proven generated/exported-solid regression and must be fixed. All blockers concern adapter-owned public behavior and demonstrated failures; none adds unsupported infrastructure, optional wrappers, concurrency or UI work.

## Implementer responsibilities

One consolidated code patch plus regression tests and scoped docs. Prove new regressions fail on 3a9c913a70cd7217b2425756f7b0990410fd5608 before correction; keep inherited 159 tests and all initial case coverage. Make localized corrections using the existing context/traversal/extrusion boundaries. Do not change shared interface or architecture unnecessarily. If a wider design is actually needed, stop and report evidence instead of widening silently.

Preserve original snapshot and both existing immutable commits. Return an exact committed clean revised snapshot, code/call-graph/interface/mutation boundary delta, logs, refreshed wheel/sdist, strict archive/metadata checks, Gearu plan and fresh noneditable wheel runs on Python3.10/3.12 with Manifold4, original gallery/export and new tests. Sync only intended corrections to live workzone; preserve legacy source, Polygon experiment, unfinished helper, generated SCAD, root/member staging and HEADs.

No self-closure. Same current reviewer pair should perform focused re-verdicts if corrections stay within accepted existing boundaries; if material shared interface/architecture/mutation/call-graph change occurs, Step5.5 requires replacement pair instead. Lane owner chooses from actual diff. At most two reviewers on each revision. No third ordinary remediation round; any further architectural cause triggers stop/redesign decision per skill, and any further blockers must be reported rather than ignored.

No push/tag/publication; no Qt/Metal/UI/optional modeling features.

