# LinearDistance — CODE-AXIS REVIEW

**Review object:** Isolated intersection clone ec377a7fa7b5052f31b1bbfb823877fb0e2d04e7, LinearDistance-DRAFT.md, clean at start and finish  
**Baseline:** e9b21c95e88e688e0ee49c15e5ffd9ce1091cc74 via `git diff HEAD^ HEAD`  
**Date:** 2026-12-30  
**Axis:** API compatibility and geometric correctness. Independent, adversarial, read-only. Filed verbatim by the lane owner.

**Verdict: NO-GO** — Three P2 findings. I pre-commit to GO on a revision resolving all three as specified.

## 0. Evidence base

Read README first, draft, diff, package exports, linear.py lines 347–385, 1210–1262 and 1331–1398. All 113 tests passed. In-memory probes reproduced each failure below.

## Problem, requirement provenance, and scope

The draft records user-requested stable direct distances after norm overflow and translation cancellation. Linear owns finite-frame accuracy. Local arithmetic fixes suffice. Core, Python OpenSCAD, Path and Lofter remain reference-only. No infrastructure prerequisite.

## 1. Findings

### [P2-1] Mixed origins lose unit gaps

linear.py:1346 subtracts Python integers and floats together. Int64 Z `2**60+1` versus `tranZ(float(2**60))` returns zero despite signed distance one. Subtract exactly before conversion. Test both argument orders expecting one.

### [P2-2] Finite orthogonal axes rejected

linear.py:1383 invokes `_unit3` whose norm overflows for XY columns `(1.5e308,±1.5e308,0)` with identity Z. `tranZ(4)` raises `MatrixInvalidError`. Rescale overflowing directions before normalization. Test signed result four.

### [P2-3] Rounded normal suppresses recovery

linear.py:1396 skips exact projection when identity X becomes `(1e308,0,1e-17)`. `tranX(1e308)` returns zero instead of approximately `-1e-17`. Detect axis alignment from original geometry. Test this displacement.

## 2. Invariant analysis

Exports, keywords, reflected handedness, ordinary shear and zero cleanup survived review.

## 3. Risks and next action

Correct the three numerical paths and rerun regression probes.
