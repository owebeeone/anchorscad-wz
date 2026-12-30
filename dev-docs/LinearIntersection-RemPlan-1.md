# Linear intersection correction

Code P2-1 and State P2-1 independently reproduced cancellation in strongly sheared input XY axes. Use an exact cross of the original binary float coordinates in the rare small-angle branch, rescale before converting to a float normal, and keep the unit-axis angular test. No new dependency or API. Verify the 7636 shear line and parallel planes and the million-coordinate direction and singular frame, including opposite Y signs. Retain the scale, conditioning, frame parity and consumer tests.
