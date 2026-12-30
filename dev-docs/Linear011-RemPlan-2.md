# Linear correction 2

Both independent reports agreed on two residuals within the four authorized corrections. No broader fixes or releases.
- Code and State P2-1. Back the two floats with an immutable buffer and reconstruct via the constructor on pickle load. Verify writes and write flags fail before and after serialization and dictionary retrieval is unchanged.
- Code and State P2-2. Use SVD rank tolerance relative to the largest singular value. Reject dependent columns and rotated collapse, keep uniform small scales valid.
- Owner probe. Rounding radians split degree/radian keys at ±82 degrees. Use rounded degree keys at comparable precision and test integer degrees from −360 to 360.
