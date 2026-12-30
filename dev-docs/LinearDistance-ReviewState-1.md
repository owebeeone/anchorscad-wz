# LinearDistance — State re-review

**Object:** `91d7278f0be2d289cd137318a0afc2ca05d6249d`, clean before and after inspection, 2026-12-30.  
**Baseline:** `ec377a7fa7b5052f31b1bbfb823877fb0e2d04e7`  
**Verdict: GO** — all three blockers closed. No new findings.

## Evidence and scope

Independent read-only review of LinearDistance-RemPlan-1.md, `git diff HEAD^ HEAD`, linear.py 1343–1412 and distances_test.py 94–117. All 118 tests passed. The changes address requested distance accuracy within Linear’s authorized functions and tests. No dependency, interface or architectural expansion.

## Prior findings

| ID | Status | Verified result |
|---|---|---|
| P2-1 | Closed | Exact mixed subtraction yields one in both orders and correct signed projections. |
| P2-2 | Closed | Both oversized orthogonal frames preserve distance without input mutation. |
| P2-3 | Closed | Both tiny tilts yield −1e−17. The earlier −1e−22 example correctly cleans to zero. |

## Invariants and next action

Independent probes confirmed symmetry, scale independence, nonmutation and cancellation recovery. Existing numerical degeneracy thresholds remain. Proceed with the reviewed revision.
