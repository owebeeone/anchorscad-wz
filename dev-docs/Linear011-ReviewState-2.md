# Linear — State re-verdict

**NO-GO** — P2-1 remains open. Clean HEAD `2a6bc5da48a93e0c66af80ec72e35e1bcb027662` verified before and after. Reviewed RemPlan-2 and `git diff HEAD^ HEAD`. All 36 tests passed. Changes stayed within authorized Linear geometry and regression tests.

| Finding | Verified result |
|---|---|
| P2-1 | Fresh and pickle-restored pairs reject writes and write flags. Array metadata remains mutable. |
| P2-2 | Closed. Rotated collapse raises `MatrixInvalidError`. Uniform tiny scale succeeds. |
| Degree keys | All 721 integer conversions passed. |

**P2-1** — `linear.py:763–778` exposes the same ndarray used for hashing. After `a=angle(sinr_cosr=(1.,0.))` and `d={a:1}`, setting `a.sinr_cosr().shape=(1,2)` makes `d.get(a)` raise `IndexError`. Changing dtype to `np.float32` silently loses lookup. NumPy 2.5 warns but permits both. Store immutable scalar data and return independent views. Test metadata changes before and after pickle.
