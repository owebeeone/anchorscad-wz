"""Run headless tests and write a verified boolean model as SCAD and STL."""
from importlib.metadata import version
import json
import os
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / 'artifacts' / 'pythonopenscad'
OUTPUT.mkdir(parents=True, exist_ok=True)
# Test examples write into cwd. Never let them overwrite the migrated my_model.scad.
os.chdir(OUTPUT)

import manifold3d as m3d
import numpy as np
import pythonopenscad as p
from pythonopenscad.m3dapi import M3dRenderer
from stl import mesh

assert Path(p.__file__).resolve().is_relative_to(ROOT / 'pythonopenscad'), p.__file__
assert version('manifold3d').split('.')[0] == '4', version('manifold3d')
print(f'Python {sys.version.split()[0]}; manifold3d {version("manifold3d")}', flush=True)
print(f'pythonopenscad: {p.__file__}', flush=True)

subprocess.run([
    sys.executable, '-m', 'pytest', str(ROOT / 'pythonopenscad' / 'tests'),
    '-o', 'python_files=*_test.py test_*.py',
    '-k', 'not test_viewer_creation', '-q', '--tb=short',
    f'--junitxml={OUTPUT / "pytest.xml"}',
], check=True)

model = (p.Cube([20, 20, 10], center=True)
         - p.Cylinder(h=12, r=3, center=True, _fn=64)).rotate([0, 0, 30]).translate([5, 2, 1])
model.write(str(OUTPUT / 'boolean-model.scad'))
context = model.renderObj(M3dRenderer())
solid = context.get_solid_manifold()
assert solid.status() == m3d.Error.NoError
expected = 4000 - 10 * 32 * 9 * np.sin(2 * np.pi / 64)
assert np.isclose(solid.volume(), expected, rtol=1e-5), solid.volume()
context.write_solid_stl(str(OUTPUT / 'boolean-model.stl'))
exported = mesh.Mesh.from_file(str(OUTPUT / 'boolean-model.stl'))
assert np.isclose(abs(exported.get_mass_properties()[0]), expected, rtol=1e-5)
assert 'difference()' in (OUTPUT / 'boolean-model.scad').read_text()
report = {
    'python': sys.version.split()[0], 'manifold3d': version('manifold3d'),
    'pythonopenscad': p.__file__, 'volume': solid.volume(),
    'expected_volume': float(expected), 'stl_triangles': len(exported.vectors),
    'scad': str(OUTPUT / 'boolean-model.scad'), 'stl': str(OUTPUT / 'boolean-model.stl'),
}
(OUTPUT / 'verification.json').write_text(json.dumps(report, indent=2) + '\n')
print(json.dumps(report, indent=2))
