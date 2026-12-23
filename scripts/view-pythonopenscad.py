"""Open the verified boolean model in Python OpenSCAD's interactive viewer."""
from importlib.metadata import version

import pythonopenscad as p
from pythonopenscad.posc_main import posc_main


def make_model():
    return (p.Cube([20, 20, 10], center=True)
            - p.Cylinder(h=12, r=3, center=True, _fn=64)).rotate([0, 0, 30]).translate([5, 2, 1])


if __name__ == '__main__':
    print(f'pythonopenscad: {p.__file__}; manifold3d: {version("manifold3d")}', flush=True)
    posc_main([make_model], default_title='Python OpenSCAD - Manifold 4 - Block with hole',
              default_width=1000, default_height=750)
