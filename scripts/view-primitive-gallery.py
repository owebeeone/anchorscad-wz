"""Run the original comprehensive Manifold conversion gallery in the native viewer."""
from importlib.metadata import version
import importlib.util
from pathlib import Path

import manifold3d as m3d
from pythonopenscad.viewer.viewer import Viewer

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / 'pythonopenscad/examples/primitive_viewer_example.py'
OUTPUT = ROOT / 'artifacts/pythonopenscad'

if __name__ == '__main__':
    spec = importlib.util.spec_from_file_location('primitive_viewer_example', SOURCE)
    example = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(example)
    creator = example.PrimitiveCreator()
    models = creator.create_primitive_models()
    for i, context in enumerate(creator.contexts):
        solid = context.get_solid_manifold()
        assert solid.status() == m3d.Error.NoError, (i, solid.status())
        print(f'Part {i}: triangles={solid.num_tri()}, volume={solid.volume()}', flush=True)
    print(f'Source: {SOURCE}: PrimitiveCreator.create_primitive_models', flush=True)
    print(f'Manifold {version("manifold3d")}; {len(creator.contexts)} contexts; '
          f'{sum(model.num_triangles() for model in models)} total triangles', flush=True)
    viewer = Viewer(models, title='Python OpenSCAD - Original Manifold validation gallery',
                    width=1100, height=850)
    OUTPUT.mkdir(parents=True, exist_ok=True)
    viewer.offscreen_render(str(OUTPUT / 'primitive-gallery.png'))
    viewer.run()
