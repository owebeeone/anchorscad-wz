# Core extrusion baseline evidence

Status **NO-GO**. Review only. No production edits, release, push or live staging. Read [DRAFT](CoreExtrusion-DRAFT.md), [Code](CoreExtrusion-ReviewCode.md), [State](CoreExtrusion-ReviewState.md) and [dispositions](CoreExtrusion-RemPlan-1.md).

The committed local review copy is under `artifacts/extrusion-review/core` at `fa3f92e47ce90bda4886a673ca6538f1e0c3fb0a`. It was clean before and after. Both reviewers examined this revision. The test file was developed separately and replayed against the snapshot and the editable checkout. The reviewers have not accepted any fixes or reviewed this later test diff.

Test SHA-256 `81f543dbcfd317acdb4a00ec85e864d22ea980976a8902457a4314a253df7eaa` matches the copy under `artifacts/extrusion-review`. All 258 original Core files still match the migration manifest.

| Run on Windows Python 3.12 with Manifold 4.0.0 | Passed | Failed |
|---|---:|---:|
| [Original suite](../artifacts/core-231/report.xml) | 70 | 19 |
| [Focused live](../artifacts/extrusion-review/geometry.xml) | 27 | 45 |
| [Focused snapshot](../artifacts/extrusion-review/frozen.xml) | 27 | 45 |
| [Combined live](../artifacts/extrusion-review/all.xml) | 97 | 64 |

Compared case names and outcomes programmatically. The focused results were identical and the combined run matched the union exactly. No expected-failure markers. Sixteen focused cases hit the same unsupported offset keyword. Other cases expose bad output or exceptions. No claim that each failed case is independent. Passing controls include four-island cleanup, rotation directions, and partial and redundant cuts. Independent Manifold probes confirmed the miter split leaves two 2 by 2 squares, contraction by three erases the square, and the round offset has area 35.121445 at 32 segments.

Run from the workzone root in PowerShell. Keep output in the artifact directory to avoid generated files in the checkout.

```powershell
$env:MPLBACKEND = 'Agg'
Push-Location artifacts/extrusion-review
try {
    ../../.venv/Scripts/python.exe -I -B -m pytest -p no:cacheprovider -q ../../anchorscad-core/tests/extrusion_geometry_test.py
    ../../.venv/Scripts/python.exe -I -B -m pytest -p no:cacheprovider -q ../../anchorscad-core/tests
} finally {
    Pop-Location
}
```
