# Direct intersection verification

The isolated baseline 14da495365743fe89c0a344841205336a65d4bc8 captures the existing Linear work. Two independent reviewers found cancellation in the same plane normal calculation at 79ae160f71aa1f0a36f6ca428f22ae922c34b7de. Three added regression cases failed before correction. Both reviewers independently closed that root after one correction at e9b21c95e88e688e0ee49c15e5ffd9ce1091cc74. Working files matched that snapshot byte for byte.

- [Code review](LinearIntersection-ReviewCode.md) and [numeric review](LinearIntersection-ReviewState.md)
- [Correction plan](LinearIntersection-RemPlan-1.md), [code closure](LinearIntersection-ReviewCode-1.md) and [numeric closure](LinearIntersection-ReviewState-1.md)

## Checks

Python 3.10 passed 96 tests both in preflight and after installing the wheel built from the source distribution. This includes 15 intersection cases. One test checks 100 generated affine triples against an independent solve of the inverse-frame plane equations. The checks cover frame ownership, orientation, reflected frames, angular tolerance, integer input, fractional output, scaling, near-parallel incidence and invalid states.

AnchorSCAD Core passed 365 tests, retaining two pre-existing snapshot failures (testDiff and testSimple).

Local timing used 1,000 reproducible rigid frame pairs (NumPy seed 18), median of five batches including GMatrix construction. Plane–line improved from 25.0 to 11.4 microseconds per call. Plane–plane improved from 72.6 to 21.2. Maximum absolute matrix differences from the pre-change implementation were 3.08e-10 and 4.55e-13 respectively. These figures are local observations, not performance guarantees.

## Conditioning

A stress probe rotated a frame randomly, offset the second plane by ten times its tilt angle in radians, and tilted about local Y. For 500 pairs per angle (seed 32), the constructed point about ten units away differed from its ideal location by up to 2.2e-8 at 1e-7 radians and 0.00165 at 1.1e-12 radians. Plane incidence residuals stayed below 6e-15. All 500 pairs at 1e-13 returned None. The angular cutoff of 1e-12 avoids treating unresolved directions as unique. Input errors are still amplified near that cutoff.

## Live file SHA256

- README.md `024ee98c5eaf21bf815f9a30c735cae896ff4ad4e1af48a4c2719bd1635e98fb`
- linear.py `2b4fd5f000a8499e0863b7e015517bc1c17d9bf1e62dce7c2a5f72aaf279b81d`
- intersections_test.py `fce5b474c40e4594d2d44b2530fe4992617d33f6885d5586d9ed2cc0917dcc30`
