"""Run a research module from a stable repository root, without installing it."""
from pathlib import Path
import os
import runpy
import sys

ROOT = Path(__file__).resolve().parents[1]


def main() -> None:
    args = sys.argv[1:]
    if not args or args[0] in {"-h", "--help"}:
        print("Usage: python scripts/run.py MODULE[.py] [arguments]")
        print("       python scripts/run.py -m unittest discover -s tests")
        print("       python scripts/run.py --list")
        return
    if args[0] == "--list":
        print("\n".join(p.stem for p in sorted((ROOT / "src").glob("*.py"))))
        return
    os.chdir(ROOT)
    sys.path[:0] = [str(ROOT / "src"), str(ROOT / "tests"), str(ROOT)]
    if args[0] == "-m":
        if len(args) < 2:
            raise SystemExit("Specify a Python module after -m.")
        sys.argv = args[1:]
        runpy.run_module(args[1], run_name="__main__", alter_sys=True)
        return
    name = args[0].removesuffix(".py")
    if Path(name).name != name:
        raise SystemExit("Use a module name from src/, without a directory prefix.")
    target = ROOT / "src" / f"{name}.py"
    if not target.is_file():
        raise SystemExit(f"Research module not found: {name}")
    sys.argv = [str(target), *args[1:]]
    runpy.run_path(str(target), run_name="__main__")


if __name__ == "__main__":
    main()
