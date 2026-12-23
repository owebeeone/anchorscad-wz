# AnchorSCAD Core extrusion verdict

Status: **accepted at 510fe4485fea254af2a48d9df986d0b3cfa2b686 after [Code](CoreExtrusion-ReviewCode-2.md) and [State](CoreExtrusion-ReviewState-2.md) reported GO. This accepts the reviewed Core extrusion changes and regressions only.**

[Evidence](CoreExtrusion-Remediation-Evidence.md) · [first plan](CoreExtrusion-RemPlan-1.md) · [second plan](CoreExtrusion-RemPlan-2.md)

Two remediation rounds used. Exactly two independent reviewers per revision. No open P0–P2 or new architectural roots. Fourteen baseline findings across twelve roots, including independent agreement on offset compatibility and modifier bypass. Both axes verified the original fixes and the owner’s four-island case. Six additional P2 findings at the next gate included independent evidence of cutter clipping under two different conditions. Both axes verified those fixes on the final revision. The owner also reproduced and corrected SCAD face orientation, then tested external STL export. No escaped production incident was reported.

Two remaining P3s both concern floating-point rounding in collapsed profiles. Code P3-1 covers the 49-slice twisted apex, where small nonzero terminal scales can cause triangulation warnings. State P3-1 covers near-duplicate ridge positions in the serialized three-subdivision case. Neither probe demonstrated material loss. Their distinct regression recipes are filed in the final reports. No further ordinary correction round under this gate.

Fifteen pre-existing test failures are outside this acceptance. The named-shape failures occur before extrusion and the graph checks compare process-global IDs. No acceptance of Core as a whole, release, workspace commit, push or tag.
