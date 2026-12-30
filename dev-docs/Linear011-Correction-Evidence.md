# Linear four-fix verification

The [authorized subset](Linear011-DRAFT-1.md) was tested against the locked PyPI wheel and a locally built candidate. Fourteen of fifteen new cases failed against the release. All 37 tests passed on the candidate, including 22 existing cases. Python OpenSCAD passed 512 with one skip and one deselection. Path passed 137. The signed distance probe in [baseline evidence](Linear011-Evidence.md) improved from 0.948683 to 5.55e-17. The opposite vector now reaches negative Z. The 500 rigid test pairs retained residuals below 8e-14.

## Decisions and limits

- Choose a stable perpendicular for an exact half-turn. Roll is underdetermined.
- Extract the nearest orthogonal frame by polar decomposition, retain reflections and translation, and reject numerical rank loss.
- Transform the plane covector using the inverse transpose on nonsingular frames. A singular transform has no unique inverse and can raise a NumPy linear algebra error.
- Compare and hash signed angles in degrees rounded to 11 decimals. This keeps full turns distinct. Sine/cosine represents the principal angle. Use a tuple for stored values and independent read-only arrays for the public accessor.

## Review history

Baseline open findings outside the four corrections remain in [the original plan](Linear011-RemPlan-1.md). The two reviewers independently reproduced storage and rank issues during correction. The final extra pass concerned only residual array metadata mutation, with no new architectural root. The isolated review clone used local snapshots 6e74edfffcf03e289ad2f8c8bfbdf40897f60579, 2a6bc5da48a93e0c66af80ec72e35e1bcb027662 and 4aae10a61429e42220c20e5269c0c7e20aebdecf. The final implementation and test files match the live Linear working tree byte for byte. SHA256 fingerprints follow.

- linear.py `4725fa2c28038977c921f3f5f86e2735100c96105971fa0ec8e3f592084d24b2`
- geometry_regression_test.py `127c9e00b3dc54ff85bca4e6dd90b0f5f22a6bf4d23e18d672efd4f9ef54cee4`

No live repository commit, tag, publication or dependency edit.

Core passed 347 with the same five pre-existing snapshot failures in testAddBetween, testAddBetween2, testDiff, testRotAlign and testSimple.
