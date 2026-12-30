# LinearDistance — STATE-AXIS REVIEW

**Review object:** Linear `ec377a7fa7b5052f31b1bbfb823877fb0e2d04e7`, isolated intersection clone, clean at both checks.  
**Baseline:** `e9b21c95e88e688e0ee49c15e5ffd9ce1091cc74`, `git diff HEAD^ HEAD`  
**Date:** 2026-12-30  
**Axis:** Numerical stability and nonmutation. Independent, adversarial, read-only. Parallel review unseen. Filed verbatim by lane owner.

**Verdict: NO-GO** — three P2 findings. I pre-commit to GO on a revision resolving all three as specified.

## 0. Evidence base

Read LinearDistance-DRAFT.md, README 246–257, linear.py 347–382, 1210–1254, 1331–1398 and distances_test.py 1–93. In-memory probes below. Pytest passed 113 tests.

## Problem, requirement provenance, and scope

The draft requires direct finite-frame distances correcting overflow and shared-translation cancellation. Linear functions, helpers, tests and documentation suffice. Core, Python OpenSCAD, Path and Lofter remain references. No infrastructure prerequisite.

## 1. Findings

### [P2-1] Mixed subtraction loses units

linear.py 1343–1346. Identity frames with int64 Z `2**60+1` and float64 Z `2**60` return zero both ways. Subtract exactly before conversion. Assert one both ways.

### [P2-2] Axis norm overflows

linear.py 1383. Orthogonal columns X=(s,s,0), Y=(-s,s,0), Z=(0,0,1), s=1.4e308 raise MatrixInvalidError for point (0,0,3). Rescale before normalization. Assert three as at s=1.

### [P2-3] Rounded normal suppresses recovery

linear.py 1395–1397. Identity with X=(1e200,0,1e-130), point (1e308,0,0), returns zero instead of −1e−22 (below cleanup). **Correction:** use X=(1e200,0,1e-125), expecting −1e−17. Allow exact recovery despite rounded sparsity. Regress this case.

## 2. Invariant analysis

Reflection, cancellation, cleanup, degeneracy and nonmutation tests passed. No persistent state.

## 3. Risks and next action

Correct and rerun boundary probes.
