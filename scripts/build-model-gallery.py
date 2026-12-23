"""Build a local AnchorSCAD Viewer dataset using Core's anchorscad_runner."""
import argparse
import importlib
import os
from pathlib import Path
import shutil
import sys
import time
import traceback
from concurrent.futures import ProcessPoolExecutor

ROOT = Path(__file__).resolve().parents[1]
SOURCES = [ROOT / project / 'src' for project in ('anchorscad', 'anchorscad-core')]
sys.path[:0] = list(map(str, SOURCES))
os.environ.update(MPLBACKEND='Agg', OPENBLAS_NUM_THREADS='1', OMP_NUM_THREADS='1')
sys.dont_write_bytecode = True


def modules():
    seen = set()
    for src in SOURCES:
        for file in sorted(src.rglob('*.py')):
            parts = file.relative_to(src).with_suffix('').parts
            if parts[0] not in ('anchorscad_models', 'anchorscad'):
                continue
            if any(p.endswith('.old') for p in parts) or file.name == '__init__.py':
                continue
            if parts[0] == 'anchorscad' and '@shape' not in file.read_text('utf8') and '@ad.shape' not in file.read_text('utf8') and file.stem not in ('extrude', 'extrude_flex'):
                continue
            name = '.'.join(parts)
            if name in seen:
                raise RuntimeError(f"Duplicate model module: {name}")
            seen.add(name)
            yield name, file


def repair_empty_exports(status, mod, out):
    """OpenSCAD can return success with an empty 3MF on tessellation errors."""
    import zipfile
    from anchorscad import core, renderer, ModelAttributes, DEFAULT_EXAMPLE_MATERIAL
    from pythonopenscad.threemf import write_3mf
    for shape in status.shape_results:
        for example in shape.example_results:
            rendered = None
            for key, entry in ((None, example), *example.parts_model_files.items()):
                if not entry.f3mf_file:
                    continue
                target = out / entry.f3mf_file
                if zipfile.is_zipfile(target):
                    continue
                if rendered is None:
                    maker, _ = getattr(mod, shape.class_name).example(example.example_name)
                    rendered = renderer.render(maker, initial_attrs=ModelAttributes(
                        material=DEFAULT_EXAMPLE_MATERIAL))
                model = (rendered.rendered_shape if entry is example
                         else next(obj for part, obj in rendered.parts.items()
                                   if core.sanitize_name(part) == key))
                tmp = target.with_suffix(".retry.3mf")
                write_3mf(model, tmp)
                if not zipfile.is_zipfile(tmp):
                    raise ValueError(f"Invalid fallback 3MF for {target}")
                os.replace(tmp, target)
                print("Recovered 3MF using Python OpenSCAD", target, flush=True)


def generate(job):
    name, file, out, options = job
    from anchorscad.runner import anchorscad_runner as ar
    try:
        mod = importlib.import_module(name)
        if Path(mod.__file__).resolve() != file:
            raise RuntimeError(f'Shadowed by {mod.__file__}')
        if getattr(mod, 'RUNNER_EXCLUDE', False) or not ar.core.find_all_shape_classes(mod):
            return name, None, None
        dest = out / 'output' / Path(*name.split('.'))
        dest.mkdir(parents=True, exist_ok=True)
        runner = ar.AnchorScadRunner(['--out_dir', str(out), '--gen-stl', '--gen-3mf',
                                      '--imgsize', '640,480', *options, str(file), name])
        runner.module = mod
        status = runner.run_module()
        status.exit_status = 0
        repair_empty_exports(status, mod, out)
        # Keep the viewer usable offline, including uncommitted model changes.
        shutil.copyfile(file, dest / file.name)
        status.source_file = (dest / file.name).relative_to(out).as_posix()
        return name, status, None
    except Exception:
        return name, None, traceback.format_exc()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out', type=Path, default=ROOT/'artifacts/gallery')
    parser.add_argument('--jobs', type=int, default=5)
    parser.add_argument('--match', default='')
    parser.add_argument('--mesh-backend', choices=('openscad', 'manifold'), default='manifold')
    parser.add_argument('--no-gen-png', action='store_true')
    args = parser.parse_args()
    options = ['--mesh-backend', args.mesh_backend]
    if args.no_gen_png:
        options.append('--no-gen-png')
    out = args.out.resolve()
    out.mkdir(parents=True, exist_ok=True)
    os.chdir(out)
    from anchorscad.runner import anchorscad_runner as ar
    from concurrent.futures import as_completed
    start = time.monotonic()
    entries = {}
    if args.match and (out/"status.json").exists():
        old = ar.rs.RunnerStatus.from_json((out/"status.json").read_text(encoding="utf8"))
        entries.update((m.module_name, m) for m in old.module_status
                       if m.module_name != "core_models.cases.rpi.rpi5" or args.match not in "anchorscad_models.cases.rpi.rpi5")
    errors = {}
    tasks = [(n, f, out, options) for n, f in modules() if args.match in n]
    with ProcessPoolExecutor(args.jobs) as pool:
        futures = [pool.submit(generate, job) for job in tasks]
        for i, future in enumerate(as_completed(futures), 1):
            name, result, error = future.result()
            print(i, '/', len(tasks), name, 'ERROR' if error else 'ok', flush=True)
            if error:
                print(error, flush=True)
                errors[name] = error
            if result:
                entries[name] = result
            if i % 10 == 0 or i == len(tasks):
                ordered = [entries[k] for k in sorted(entries)]
                status = ar.rs.RunnerStatus([str(s) for s in SOURCES], time.monotonic()-start,
                    ordered, [e for m in ordered for e in m.examples_with_error_output])
                tmp = out/'status.tmp'
                tmp.write_text(status.to_json(indent=2), encoding='utf8')
                os.replace(tmp, out/'status.json')
    print('Failed modules:', list(errors))


if __name__ == '__main__':
    main()
