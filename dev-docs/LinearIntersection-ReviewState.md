# LinearIntersection — STATE-AXIS REVIEW

**Review object:** `intersection` at `79ae160f71aa1f0a36f6ca428f22ae922c34b7de`, including `LinearIntersection-DRAFT.md`, clean at both checks.  
**Baseline:** `14da495365743fe89c0a344841205336a65d4bc8` via `git diff HEAD^ HEAD`.  
**Date:** 2026-12-30  
**Axis:** Numeric stability, invalid states and nonmutation. Independent, adversarial, read-only. No reliance on parallel review. Filed verbatim by lane owner.

**Verdict: NO-GO** — one P2. I pre-commit to GO on a revision that resolves P2-1 as specified.

---

## 0. Evidence base

Read draft, AGENTS, README intersection sections, `linear.py` changes around 1205–1316 and `intersections_test.py` 1–106. Cache-disabled pytest passed 93 tests. Ran in-memory affine probes.

## Problem, requirement provenance, and scope

The draft requests direct intersections preserving oriented frames, correcting lost offsets and scaled lines. Linear-only changes are authorized. Local numerical correction suffices. No dependency or infrastructure changes required.

## 1. Findings

### [P2-1] Cancellation invents a unique intersection

`linear.py:1228–1235`, `_plane_axes` crosses nearly parallel normalized columns directly. Use identity frames with plane X=(1000000,1000001,1000002), Y=(1000000,1000002,1000003), line Z=X and line origin=(0,0,1). The line is exactly parallel, yet `plane_line_intersect` returns x≈2.77344e10 instead of documented `None`. Setting plane Z=X also incorrectly accepts a singular plane against the identity line. Stabilize the cross using signed direction subtraction before crossing close axes. Regress both cases, expecting `None` and `MatrixInvalidError` respectively.

## 2. Invariant analysis

Tests confirmed nonmutation, scale invariance for orthogonal frames, overflow rejection and reflection handedness. No persistent state exists.

## 3. Risks and next action

Near-cutoff conditioning remains sensitive. Correct P2-1 and rerun probes and suite.
