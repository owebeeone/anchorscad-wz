**GO — P2-1 closed.** Verified `4aae10a61429e42220c20e5269c0c7e20aebdecf`, clean before and after. All 37 tests passed.

Immutable scalar storage and fresh arrays preserve dictionary lookup after shape and dtype changes, including after pickle round-trips. Direct item writes remain blocked. The original reshaping counterexample now returns the expected value through both the original and equivalent degree key.

The diff stays within the authorized Linear angle storage correction and regression tests. No dependency changes.
