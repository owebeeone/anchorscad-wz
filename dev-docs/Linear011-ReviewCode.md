# Linear 0.1.1 — CODE-AXIS REVIEW

**Review object:** Released wheel 304c3cc8c42c1eec6794589717007d1364832f5449533acd1ea409d303d52eab, dev-docs/Linear011-DRAFT.md c3b7257024e6814901e95729583570c66974e578ff83c70e5e54cb42e96ff577  
**Baseline:** `git show` f86e10256df41029a744747ce766fb57b615d605 and clean main 67f4e7cc89b6e2712c4ccd7da674d7994bb44dfd  
**Date:** 2026-12-30  
**Axis:** Code and consumer compatibility. Independent, adversarial, read-only. Parallel review unseen. Filed verbatim by lane owner.

**Verdict: NO-GO** — Seven P2 public-contract defects. No demonstrated failure in inspected Python OpenSCAD calls.

---

## 0. Evidence base

Tuple unchanged at both checks. Wheel, release and main `linear.py` identical by SHA256. Read README first, then `linear.py` 143–175, 377–405, 472–504, 585–857, 888–1305 and `tests/linear_test.py` rotation/sweep cases. Wheel-backed pytest passed 22 tests. Python `-B` probes below.

## Problem, requirement provenance, and scope

DRAFT records operator request to assess immutable Linear reliability. Only review documentation authorized. Python OpenSCAD, Core, Path and Lofter remain references. Linear owns advertised geometry and input handling. Local corrections suffice. No infrastructure or dependency change demonstrated necessary.

## 1. Findings

### [P2-1] Incorrect line direction
`linear.py` 1267–1282 uses inverse rows. Intersect `tranZ(3)` with `scale([2,1,1])*rotY(45)` and x becomes 1.5 instead of 6. Use forward Z column and assert point incidence.

### [P2-2] Descale changes rotation
472–475 normalizes rows. `(rotZ(45)*scale([2,1,1])).descale()` returns nonorthogonal rows. Normalize basis columns and assert recovery of `rotZ(45)`.

### [P2-3] Antiparallel alignment
1125–1130 mistakes zero cross product for coincidence. `rot_to_V(X_AXIS,-X_AXIS)` leaves X unchanged despite README 111. Check dot sign and test perpendicular half-turn.

### [P2-4] Positive angle loses half-turn
597–599 wraps modulo π. `angle(180).pos_radians()` returns zero. Wrap modulo 2π and assert π.

### [P2-5] Numeric keyword fails
933,966,998,1062 assume `Angle`. `rotZ(angle=45)` raises AttributeError despite numeric signature. Convert numbers and test positional equivalence across X/Y/Z/V.

### [P2-6] Pair dispatch rejects library output
969,1001,1065 truth-test arrays. `rotV(Z_AXIS,sinr_cosr=angle(45).sinr_cosr())` raises ValueError. Check against None and test X/Y/V roundtrips.

### [P2-7] Valid alignment divides by zero
1146–1169 normalizes zero cross product. `rotAlign(Z_AXIS,X_AXIS,Z_AXIS)` raises MatrixInvalidError despite satisfied alignment. Handle parallel normals and assert identity.

### [P3-1] README examples fail
75,87–103 call property `rotX()` and omit imports. Use `.rotX`, supply names and execute examples.

## 2. Invariant analysis

README transform produced expected coordinates. Rigid intersections and `text_utils.py` 256–261 inverse-angle/tuple Z rotation passed. `viewer/axes.py` 273 uses ordinary translation.

## 3. Risks and next action

Consumer coverage is partial. Request separately authorized Linear fixes and regression tests before general endorsement.
