# Linear011 — CODE-AXIS REVIEW

**Review object:** Linear 6e74edfffcf03e289ad2f8c8bfbdf40897f60579, Linear011-DRAFT-1.md, clean before and after.  
**Baseline:** 67f4e7cc89b6e2712c4ccd7da674d7994bb44dfd, `git diff HEAD^ HEAD`.  
**Date:** 2026-12-29  
**Axis:** Interfaces and compatibility. Independent, adversarial, read-only. Parallel review unseen. Filed verbatim by lane owner.

**Verdict: NO-GO** — two P2 findings. I pre-commit to GO on resolving both as specified.

## 0. Evidence base

Read README first, AGENTS, DRAFT, RemPlan, Evidence, changed ranges and regression tests. All 33 tests passed. In-memory probes below.

## Problem, requirement provenance, and scope

Operator authorized four Linear geometry/key corrections and tests. Local remedies suffice. Dependencies and consumers remain reference-only. No infrastructure prerequisite or scope expansion.

## 1. Findings

### [P2-1] Angle keys mutate after deserialization

`linear.py:657–668,762–775` hashes exposed storage. Pickle-roundtrip `angle(sinr_cosr=(1,0))`, insert into dictionary, then assign `a.sinr_cosr()[:] = (0,1)`. The restored array is writable and lookup by the same frozen key fails. Preserve immutable backing across reconstruction and regression-test this sequence.

### [P2-2] Descale misses collapsed frames

`linear.py:473–482` checks exact singular-value zero. Identity with upper-left 2×2 block all ones gives minimum singular value `1.43e-17`. `.N` returns near identity despite ambiguous orientation. Apply scale-aware rank detection and test this case for `MatrixInvalidError`.

## 2. Invariant analysis

|Prior example|Rerun|
|---|---|
|Code P2-2|45° rotation recovered, determinant ≈1|
|Code P2-3|X→−X and X→X pass|
|Affine distance|Residual 5.55e−17|
|Angle keys|Quarter-turn lookup succeeds, zero distinct from 360°|

## 3. Risks and next action

Other inherited findings remain deferred per RemPlan. Correct both changed-range defects and rerun tests.
