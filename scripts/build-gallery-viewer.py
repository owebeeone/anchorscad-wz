"""Build the React viewer into the local gallery without editing the viewer checkout."""
from pathlib import Path
from tempfile import TemporaryDirectory
import argparse
import shutil
import subprocess

root = Path(__file__).resolve().parents[1]
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("viewer", nargs="?", default=root/"anchorscad-viewer", type=Path, help="Path to the anchorscad-viewer source checkout")
parser.add_argument("--gallery", choices=("gallery", "direct-gallery"), default="gallery")
args = parser.parse_args()
npm = shutil.which("npm.cmd") or shutil.which("npm")
if not npm:
    raise SystemExit("Node and npm are required to rebuild the UI")
out = root/"artifacts"/args.gallery
out.mkdir(parents=True, exist_ok=True)
with TemporaryDirectory(dir=out.parent) as temp:
    build = Path(temp)/"viewer"
    shutil.copytree(args.viewer, build, ignore=shutil.ignore_patterns(
        ".git", "node_modules", "dist", "public", ".env*"))
    subprocess.run([npm, "ci", "--prefer-offline", "--ignore-scripts", "--no-audit", "--no-fund"],
                   cwd=build, check=True)
    subprocess.run([npm, "run", "build"], cwd=build, check=True)
    shutil.copytree(build/"dist", out, dirs_exist_ok=True)
