# Linear correction — STATE-AXIS REVIEW

**Review object:** Linear `6e74edfffcf03e289ad2f8c8bfbdf40897f60579`, clean before and after  
**Baseline:** `67f4e7cc89b6e2712c4ccd7da674d7994bb44dfd` via `git diff HEAD^ HEAD`  
**Date:** 2026-12-30  
**Axis:** Numeric and mutable state. Independent, adversarial, read-only. No parallel report consulted. Filed verbatim by lane owner.

**Verdict: NO-GO** — two P2 findings. I pre-commit to GO on a revision resolving both as specified.

## 0. Evidence base

Read DRAFT-1, RemPlan-1, Evidence, prior State review, changed hunks and regression tests. In-memory Python probes and pytest with caches disabled. All 33 tests passed.

## Problem, requirement provenance, and scope

DRAFT-1 authorizes four Linear fixes and tests. Local remedies suffice. Consumers and dependencies remain read-only. No infrastructure prerequisites.

## 1. Findings

### [P2-1] Public pair mutation invalidates keys

`linear.py:657–670,763–779` hashes mutable storage. Pickle-round-trip `a=angle(sinr_cosr=(1.,0.))`, insert `d={a:1}`, then `a.sinr_cosr()[:]=(0,1)`. `d.get(a)` returns `None`. Even fresh pairs permit `setflags(write=True)`. Store immutable scalars and expose defensive copies. Test both sequences for stable lookup.

### [P2-2] Exact zero misses collapsed frames

`linear.py:474–481` returns an arbitrary orientation for `rotY(45)*scale([1,1,0])*rotY(45)` despite determinant zero. Smallest singular value is `1.58e-17`. Apply a numerical rank criterion and assert `MatrixInvalidError` for this rotated collapse.

## 2. Invariant analysis

|Prior case|Rerun|
|---|---|
|State P2-1|Determinant 0.9999999999999999|
|State P2-2|X maps to −X|
|Affine distance|5.55e−17|
|Angle keys|Quarter lookup succeeds, turns distinct|

## 3. Risks and next action

No architectural changes required. Fix both changed-range defects and rerun tests. Other inherited findings remain deferred.
