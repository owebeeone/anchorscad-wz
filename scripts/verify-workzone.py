"""Check local dependency imports, their tests, and Python OpenSCAD integration."""
from pathlib import Path
import subprocess
import sys

import anchorscad_lib.linear as linear
import anchorscad_lib.test_tools as test_tools
import anchorscad_lib.utils as utils
import datatrees
import xdatatrees
import anchorscad_lib.threemf as threemf

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / 'artifacts/dependency-migration'
OUTPUT.mkdir(parents=True, exist_ok=True)

for name, module in [('anchorscad-test-tools', test_tools), ('anchorscad-utils', utils),
                     ('anchorscad-linear', linear), ('datatrees', datatrees),
                     ('xdatatrees', xdatatrees), ('anchorscad-3mf', threemf)]:
    path = Path(module.__file__).resolve()
    assert path.is_relative_to(ROOT / name), path
    print(f'{name}: {path}', flush=True)
    command = [sys.executable, '-I', '-B', '-m', 'pytest', str(ROOT / name / 'tests'),
               '-p', 'no:cacheprovider', '-q', '--tb=short',
               f'--junitxml={OUTPUT / (name + "-tests.xml")}']
    if name in ('anchorscad-linear', 'xdatatrees'):
        command += ['-o', 'python_files=*_test.py']
    subprocess.run(command, cwd=OUTPUT, check=True)

subprocess.run([sys.executable, str(ROOT / 'scripts/verify-pythonopenscad.py')], check=True)
