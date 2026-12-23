# Python OpenSCAD Manifold4 renderer — acceptance and release handoff

Status: **accepted at 3ddc89ecc055c43476873152c48852328184ede7 after Manifold4-Renderer-ReviewCode-2.md and Manifold4-Renderer-ReviewState-2.md reported GO; this accepts the reviewed Manifold renderer and prepared 2.3.0rc1 candidate only**.

No publication, tag, push or GitHub Release has occurred or is authorized by this record. The live workzone source remains reviewable and uncommitted, preserving the user's experiments and existing staging.

## Exact reviewed object

- Final standalone source: ../artifacts/release-2.3.0rc1/remediation-2, clean at 3ddc89ecc055c43476873152c48852328184ede7.
- Previous checkpoints: 3a9c913a70cd7217b2425756f7b0990410fd5608 and de970973ffe707e4c5c811dc93a4e1f21bba4275.
- Original source baseline: c51d2289ccffa305f269f8afe27ff565ed904ef1.
- Controlling intent: original operator directive and the source's Manifold4-Release-DRAFT.md plus both remediation DRAFTs.
- The candidate is Python package 2.3.0rc1; Gearu spells it 2.3.0-rc.1.

## Review ledger and merged disposition

Three review gates used exactly two independent peer-blind reviewers each. Reports are filed verbatim beside this record.

1. Initial Code/State gate: both NO-GO. Fourteen unique blocking roots after deduplication. Eight roots independently converged, including grouped CSG, multi-child reductions, planar resize/modifiers, disabled/empty propagation, taper and named transparency.
2. Remediation1 gate: original examples corrected, but incomplete nested-empty handling and two new bounded blockers (direct skip construction, DEBUG altering twisted geometry) remained. Both axes NO-GO.
3. Remediation2 final gate: both GO on the same exact tuple. Every inherited blocking counterexample verified closed; initial regressions remain passing. One new P3 preview-shading issue remains.

Two consolidated remediation patches were used. Fresh replacement pairs were required when shared context/traversal and then shared private call graphs changed. No reviewer identified a new architectural root cause. No unbounded remediation or third reviewer on a revision was used.

The lane owner accepts every demonstrated P2 correction and the final GO/GO. No optional Manifold wrappers, new infrastructure, cross-platform guarantee or unrelated viewer redesign was made a release prerequisite.

## Verification and artifacts

- 230 headless tests passed; one opt-in GUI test deselected.
- Fresh noneditable wheel installations passed on Python 3.10.16 and 3.12.11 with Manifold 4.0.0; imports resolve from the fresh installation.
- Historical user-confirmed 17-context gallery and per-part model/export checks pass.
- Wheel built from sdist; strict Twine metadata, archive-content audits, and source-to-wheel Python module parity pass.
- Gearu 0.1.1 read-only plan passes with the new root gearu.toml. Configured checks executed separately; gearu release was not run.
- Legacy 163 source hashes, live Polygon experiment, unfinished helper, generated SCAD, original live HEAD/index/bootstrap staging preserved.
- Final reviewers each independently ran the 230-test suite and original remaining probes against the exact final tuple.

Final distributions:
- ../artifacts/release-2.3.0rc1/remediation-2/dist/pythonopenscad-2.3.0rc1-py3-none-any.whl
- ../artifacts/release-2.3.0rc1/remediation-2/dist/pythonopenscad-2.3.0rc1.tar.gz

SHA256:
- Wheel: 337d72c8b22af7374b26d4ec1037d46d9e7f232213fb4db9cee160490ef93594
- Sdist: 08e64960fb61892f88c6be04b77b85786a61bf7d0df231e0d1921059cc3119f2

The lane owner independently rechecked final HEAD/clean status and both artifact hashes. See Manifold4-Renderer-Remediation-2-Evidence.md and final snapshot/dist JUnit/archive inventory for build/install evidence.

## Recorded nonblocking follow-up

State final report P3-3: DEBUG membership for twisted extrusion with nonuniform taper can be classified incorrectly because inverse rotation/scaling order is wrong. Fully DEBUG translated rectangle with twist90, scale[0.5,1.2] has 12 vertices alpha0.5 and 30 alpha1.0. Lane-owner reproduction confirmed these counts, identical mesh positions and indices, and identical volumes 3.906304389294927.

This affects highlight shading only; no solid geometry/export change was found. It is not the documented interpolation-at-seam policy (the reproduction has no normal region). File as a bounded follow-up, not an extra remediation package under the review-loop skill's P3 rule. Closure: correct inverse order and assert all-debug alpha plus independently expected mixed-region membership while retaining geometry/property/export parity. Full reproduction and source lines are in Manifold4-Renderer-ReviewState-2.md.

Existing PyOpenGL configuration warning, opt-in GUI coverage, float precision and absent optional advanced wrappers remain declared limitations. Actual GUI/gallery was shown earlier; this gate does not certify every GUI path or other operating systems.

## Release preparation available

The member's README contains the Manifold4 support announcement with accurate unpublished candidate status. CHANGELOG.md, MANIFOLD4.md, RELEASE.md and gearu.toml provide notes, feature gaps and the reviewable release procedure. Workzone migration audit/environment files and unfinished experiments are excluded from distributions.

Acceptance stops at this prepared candidate. A future explicit release instruction may land the intended changes on a clean release branch and invoke the documented Gearu/workflow route; it must keep experiments separate and not reuse an already published tag.

