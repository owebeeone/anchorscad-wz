# Linear 0.1.1 dependency evidence

The PyPI wheel matched the lock digest in [the brief](Linear011-DRAFT.md). The extracted wheel was first on PYTHONPATH. The source and tests on Linear main match the version commit ignoring line endings. The module reports 0.1.0 while wheel metadata reports 0.1.1.

- Linear tests against the release passed 22 of 22.
- Path at a39a322684e70b9d91531cf99bb0e798e057a044 passed 137 of 137 with the released wheel.
- The Path rotation adapter uses angle(degrees=value).radians(). The following issues have no demonstrated effect on that conversion.

## Independent probes on the released wheel

The six residuals check that the calculated line lies on both planes, its direction lies in both planes, and the calculated point lies in its plane and on its line. All 500 rigid pairs stayed below 8e-14. A point constructed in the local XY plane of a rotated, nonuniformly scaled frame gave distance 0.948683 instead of zero. The plane distance code in linear.py uses transformed Z instead of the normal to transformed X and Y. Use inverse transpose for nonsingular affine frames or explicitly restrict supported frames. Core uses this function for half-space checks in polyhedron_from_planes.py. No actual Core failure established.

```python
import numpy as np
import anchorscad_lib.linear as l
print(l.__file__,l.__version__,np.__version__)
rng=np.random.default_rng(560)
def pose():
 return l.translate(rng.normal(size=3))*l.rotV(rng.normal(size=3),rng.uniform(-180,180))
errors=[]
for i in range(500):
 a,b=pose(),pose()
 x=l.plane_intersect(a,b)
 y=l.plane_line_intersect(a,b)
 def coords(m,n): return (m.I*n).A
 errors.append([abs(coords(a,x)[2,3]),abs(coords(b,x)[2,3]),abs(coords(a,x)[2,2]),abs(coords(b,x)[2,2]),abs(coords(a,y)[2,3]),np.linalg.norm(coords(b,y)[:2,3])])
print('rigid residual maxima',np.max(errors,axis=0))
a=l.IDENTITY
b=l.rotY(45)*l.scale([2,1,1])*l.rotY(45)
p=b*l.tranX(1)
print('coplanar affine distance',l.distance_between_point_plane(p,b))
print('opposed',l.rot_to_V(l.Z_AXIS,-l.Z_AXIS)*l.Z_AXIS)

from math import pi
a,b = l.angle(90), l.angle(radians=pi/2)
print(a == b, {a: "v"}.get(b))  # True, None
c = l.angle(sinr_cosr=(0,1))
print(l.angle(0)==c, l.angle(360)==c, l.angle(0)==l.angle(360))  # True, True, False
```

AngleDegrees and AngleRadians compare across units but inherit distinct generated hashes. Equality with AngleSinCos loses turns. Decide how to distinguish directed sweep extent from equivalent orientation before changing equality. Require consistent dictionary lookup for equal keys or explicitly make the approximate comparisons unhashable. Opposite vectors preserve the starting direction in rot_to_V. Parallelism alone satisfies the narrow docstring, so distinguish direction-sensitive callers from that documentation.

Python OpenSCAD at 86accebd194b870aa9965b5b1e1902cb06ae4207 with the extracted release first on PYTHONPATH and the local Path and Lofter implementations passed 512 tests, with one skip and one deselection. This tests the released Linear dependency independently of the temporary bundle prototype.
