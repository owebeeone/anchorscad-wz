# Linear011 — Code re-review

**Verdict: NO-GO** — one remaining P2. HEAD `2a6bc5da48a93e0c66af80ec72e35e1bcb027662` clean before and after. All 36 tests passed.

| Prior finding | Verified result |
|---|---|
| P2-1 | Pickled pair rejects item writes and retains lookup. Metadata mutation remains possible. |
| P2-2 | Dependent columns and rotated collapse rejected. Uniform tiny scale accepted. |

### P2-1 — Exposed array metadata still changes key behavior

`linear.py:762–778` protects bytes but exposes the stored ndarray. With `a = angle(sinr_cosr=(1,0))` and `d = {a:1}`, assigning `a.sinr_cosr().shape = (1,2)` succeeds with a NumPy deprecation warning. `d[a]` then raises `IndexError`. Store an immutable tuple and expose fresh array views. Test lookup after reshaping returned arrays.

The changed range stays within authorized Linear fixes. Degree/radian lookup passed across −360° through 360°. No dependency changes required.
