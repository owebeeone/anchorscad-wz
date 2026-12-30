**GO — P2-1 closed.** Verified clean HEAD `4aae10a61429e42220c20e5269c0c7e20aebdecf` before and after review. RemPlan-3 and the commit diff confirm the change is confined to Linear angle storage and regression tests.

Fresh and pickle-restored keys retained 90° and matching dictionary lookup after both shape and dtype mutations. Immutable scalar pairs isolate stored angle values from returned arrays.

All 37 tests passed. No remaining blocker within the authorized correction scope.
