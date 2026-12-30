# Linear distance acceptance

The [brief](LinearDistance-DRAFT.md) covers distance math only. Both [code](LinearDistance-ReviewCode.md) and [state](LinearDistance-ReviewState.md) reviewers rejected ec377a7fa7b5052f31b1bbfb823877fb0e2d04e7 for three shared issues. All five new cases failed before the [correction](LinearDistance-RemPlan-1.md). Both [code](LinearDistance-ReviewCode-1.md) and [state](LinearDistance-ReviewState-1.md) reviewers verified all three closures on isolated 91d7278f0be2d289cd137318a0afc2ca05d6249d and reported GO. No open blockers. The distance implementation, tests and README match the live files for that scope.

- 22 distance cases passed. Both reviewers passed 118 Linear tests. With the separately requested signatures and annotation test, Python 3.10 preflight and installed candidate wheel each passed 119 tests. Core passed 365 with the same two baseline snapshot differences in testDiff and testSimple.
- Median of five batches of 1,000 rigid pairs. Old and new point distance 4.29 and 1.00 microseconds per call. Signed plane distance 10.87 and 8.55 microseconds. Maximum absolute differences 7.11e-15 and 1.43e-14 respectively.
- Exact fallback costs more on tangential and integer inputs. Frame degeneracy thresholds and the absolute zero cleanup below 1e-20 remain. No live commit or release.

