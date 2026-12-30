# Direct Linear distances

**Accepted at isolated snapshot 91d7278f0be2d289cd137318a0afc2ca05d6249d for point and signed plane distances only.** [Code](LinearDistance-ReviewCode-1.md) and [State](LinearDistance-ReviewState-1.md) both reported GO after one correction round. No open blockers. [Evidence](LinearDistance-Evidence.md). Live edits uncommitted. No release.

# Direct Linear intersections

Status **accepted at isolated snapshot e9b21c95e88e688e0ee49c15e5ffd9ce1091cc74 after [Code](LinearIntersection-ReviewCode-1.md) and [State](LinearIntersection-ReviewState-1.md) reported GO. This accepts the two intersection functions only.** Dual gate, one correction round. Both reviewers found the same cancellation root and verified closure. No remaining blockers in scope. [Evidence](LinearIntersection-Evidence.md). Live changes uncommitted. No release.

# Linear four-fix checkpoint

Status **accepted at isolated snapshot 4aae10a61429e42220c20e5269c0c7e20aebdecf after [Code](Linear011-ReviewCode-3.md) and [State](Linear011-ReviewState-3.md) reported GO. This accepts the four authorized fixes only.** Two correction rounds plus one nonarchitectural residual pass. [Evidence and limits](Linear011-Correction-Evidence.md). Live changes uncommitted. Remaining baseline issues are separate.

# Linear 0.1.1 dependency assessment

Dual baseline review of f86e10256df41029a744747ce766fb57b615d605 and the locked wheel. **NO-GO for general geometry acceptance**. No failure in tested Python OpenSCAD and Path integration. Twelve P2 reports with two overlaps plus two independent owner findings. Zero remediation rounds. [Decision and regression plan](Linear011-RemPlan-1.md). Review only, no release or live code changes.

# AnchorSCAD Core extrusion checkpoint

Status: **accepted at 510fe4485fea254af2a48d9df986d0b3cfa2b686 after CoreExtrusion-ReviewCode-2.md and CoreExtrusion-ReviewState-2.md reported GO. This accepts Core extrusion and regression coverage only.**

Dual gate, two rounds completed, no open blockers. [Verdict and residuals](CoreExtrusion-Acceptance.md) and [verification](CoreExtrusion-Remediation-Evidence.md). Live files match the local review snapshot. No live commit or release. Two nonblocking tip precision findings and 15 unrelated baseline failures remain.

## Historical baseline

# Core extrusion review checkpoint

Status **NO-GO** at `fa3f92e47ce90bda4886a673ca6538f1e0c3fb0a`. Dual baseline review, zero remediation rounds. [Evidence](CoreExtrusion-Evidence.md) and [merged plan](CoreExtrusion-RemPlan-1.md). Fourteen P2 reports, twelve distinct reviewer roots, two independent overlaps. Additional four-island defect from pre-review reproduction. Tests in place before fixes. No acceptance, release, or production changes. Next decision is whether to begin remediation.

## Earlier checkpoint retained for history

# Python OpenSCAD Manifold4 release checkpoint

Status: **accepted at 3ddc89ecc055c43476873152c48852328184ede7 after Manifold4-Renderer-ReviewCode-2.md and Manifold4-Renderer-ReviewState-2.md reported GO; this accepts the reviewed renderer and prepared 2.3.0rc1 candidate only**.

Review tier: mandatory dual peer-blind release gate under review-loop. Three gates, exactly two independent reviewers per revision, two consolidated remediation rounds. New architectural root causes: 0. No open P0/P1/P2.

Final source: artifacts/release-2.3.0rc1/remediation-2; clean exact checkpoint. Prior tuples 3a9c913a70cd7217b2425756f7b0990410fd5608 and de970973ffe707e4c5c811dc93a4e1f21bba4275 preserved; baseline c51d2289ccffa305f269f8afe27ff565ed904ef1.

Evidence: 230 headless tests pass (one GUI deselected), fresh wheel installs Python 3.10/3.12 with Manifold 4.0.0, original 17-context gallery/export, artifact audits/hash/source parity and Gearu read-only plan. See Manifold4-Renderer-Acceptance.md and Manifold4-Renderer-Remediation-2-Evidence.md.

Residual: final State P3-3, DEBUG shading under combined twist/nonuniform taper; geometry/export unchanged. Recorded nonblocking follow-up; no new package. No further required review-loop work outstanding.

Live source corrections synced, uncommitted. Legacy source/Polygon experiment/unfinished helper/generated SCAD/bootstrap staging preserved. Workzone metadata is managed only by GWZ.

No tag, push, registry publication or GitHub Release. Future release must use the documented Gearu/workflow route with separate authorization.
