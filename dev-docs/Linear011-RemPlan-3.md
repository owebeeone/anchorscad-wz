# Linear key storage correction

Both reviewers confirmed the same residual P2-1. This is a local nonarchitectural correction to the same storage defect. Store immutable scalar pairs and give each caller an independent array. Verify shape and dtype changes do not alter key lookup before and after serialization. No other corrections.
