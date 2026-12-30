# AnchorSCAD Linear 0.1.1 — STATE-AXIS REVIEW

**Review object:** Released wheel SHA256 `304c3cc8c42c1eec6794589717007d1364832f5449533acd1ea409d303d52eab`, `dev-docs/Linear011-DRAFT.md` SHA256 `c3b7257024e6814901e95729583570c66974e578ff83c70e5e54cb42e96ff577`  
**Baseline:** Linear release `f86e10256df41029a744747ce766fb57b615d605`, clean main `67f4e7cc89b6e2712c4ccd7da674d7994bb44dfd` via `git show`  
**Date:** 2026-12-30  
**Axis:** Geometry, mutable state and packaging. Independent, adversarial, read-only. No parallel report consulted. Filed verbatim by lane owner.

**Verdict: NO-GO** — five P2 and two P3 findings.

---

## 0. Evidence base

Verified both hashes, HEAD and clean status before and after. Read README lines 34–147 selectively, wheel METADATA 1–28, `__init__.py`, `linear.py` 124–175, 224–311, 346–530, 1023–1054, 1114–1134, 1192–1318. Wheel-backed Python 3.13 probes reproduced findings below. All 22 tests passed with bytecode and pytest cache disabled.

## Problem, requirement provenance, and scope

The operator requested dependency reliability review. Linear owns documented geometry and package identity. These public failures preclude unrestricted endorsement. No Python OpenSCAD call-site failure was established. Only review documentation is authorized. No infrastructure or dependency change is prerequisite.

## 1. Findings

### [P2-1] Descaling changes rotation
`linear.py:472–475` normalizes rows. `(rotZ(45)*scale([2,1,1])).N` has determinant 0.8, distorting directions. Extract rotation respecting local scale. Assert equality with `rotZ(45)` and orthogonality.

### [P2-2] Opposite directions collapse to identity
`1125–1132` ignores cosine sign. `rot_to_V(X_AXIS,-X_AXIS)*X_AXIS` returns positive X, violating README alignment. Choose a perpendicular half-turn axis and test both parallel signs.

### [P2-3] Unstable normalization
`256–275` squares before scaling. X magnitudes `1e200`, `1e-200`, zero normalize respectively to zero, nonfinite and NaN vectors. Use scaled norms and reject undefined directions. Test unit output and zero rejection.

### [P2-4] Mutable identity contaminates later calls
`511–513,531,1129` expose shared storage. After `IDENTITY.A[0,3]=42`, same-axis alignment translates by 42. Protect constants and verify subsequent rotations remain pure.

### [P2-5] Homogeneous coordinates escape validation
`154–155,233–240,463–464` permit changing a validated vector’s fourth value through its original `(4,1)` array or setting `IDENTITY.copy()[3,3]=0`. Isolate storage and enforce homogeneous invariants across mutations. Test both writes.

### [P3-1] Wrong invalid-vector diagnostic
`138–140` indexes a 1D array twice. Use `[3]` and assert `[0,0,0,0]` raises `VectorInvalidError`, currently `IndexError`.

### [P3-2] Stale runtime version
`__init__.py:5` reports 0.1.0 against 0.1.1 metadata, misleading diagnostics. Derive and test version equality.

## 2. Invariant analysis

Matrix copies isolated writes. Scaled XY-plane distance from Z=6 remained 6. No persistent writes or recovery protocol involved.

## 3. Risks and next action

Map affected operations to consumer use before deciding upgrade priority.
