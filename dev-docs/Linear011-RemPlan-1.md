# Linear 0.1.1 dependency verdict and proposed corrections

**NO-GO for unrestricted geometry use.** The released wheel passed the tested Python OpenSCAD and Path workflows. No blocker to bundling either library was demonstrated. See [evidence](Linear011-Evidence.md), [Code](Linear011-ReviewCode.md) and [State](Linear011-ReviewState.md).

Twelve P2 reports describe ten distinct issues. Both reviewers independently reproduced incorrect descaling and opposite direction alignment. Core uses these functions at core.py 637, 796 and 1016 and extrude.py 3568 and 3593. These call sites establish exposure, not a measured failure in a specific model.

## Proposed Linear patch and regression criteria

All issues remain open against the immutable release. Prioritize the first two. Each row gives one disposition and its closure check.

| Finding | Proposed correction | Test |
|---|---|---|
| Code P2-2, State P2-1 | Account for local scale on basis columns and document treatment of shear | Recover a 45 degree rotation with determinant one after local 2× X scale |
| Code P2-3, State P2-2 | Distinguish opposite vectors from coincident directions using dot sign | Map X to negative X with proper rotation and X to itself unchanged |
| Code P2-1 | Use the transformed line direction | Intersect the scaled line in Code at X=6 |
| Code P2-4 | Wrap over a full turn | Preserve π and normalize negative angles |
| Code P2-5 | Accept numeric angle keyword per signature | Match positional rotations on all four functions |
| Code P2-6 | Test presence of a pair explicitly | Round-trip NumPy sine and cosine pairs |
| Code P2-7 | Handle an already aligned plane before normalization | Preserve the Z axis and leave X in XY without error |
| State P2-3 | Normalize with stable scaling and reject zero vectors | Require unit output for both magnitude extremes and explicit zero error |
| State P2-4 | Protect identity from global mutation | Following an attempted write, equal-axis rotation has no translation |
| State P2-5 | Validate homogeneous components and eliminate mutable input aliases | Exercise both invalid writes in State |
| Evidence, affine plane distance | Compute the plane normal from transformed tangents or inverse transpose | The constructed on-plane point must have zero distance |
| Evidence, angle keys | Establish compatible equality and hashing without discarding signed sweep extents | Equal angles must behave consistently as keys, test whole turns separately |

Nonblocking follow-ups include running README examples, fixing invalid-vector diagnostics and deriving the runtime version from metadata. No external prerequisite, publication or source edit is part of this dependency assessment. A corrected candidate would need focused re-review and consumer regression tests.
