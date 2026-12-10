"""Repository locations and resolution of paths stored in historical protocols.

Scientific modules share one data/results root regardless of the current directory.
The resolver accepts the pre-reorganization ``outputs/`` prefix and bare Python
module names recorded by earlier experiments. It does not search the filesystem
or replace missing checkpoints with alternative files.
"""
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
SOURCE_DIR = PROJECT_ROOT / "src"
TESTS_DIR = PROJECT_ROOT / "tests"
RESULTS_DIR = PROJECT_ROOT / "results"
DATA_DIR = PROJECT_ROOT / "data"


def repository_path(relative: str | Path) -> Path:
    path = Path(relative)
    if path.is_absolute():
        return path
    if path == Path("criterios_prontidao_anomalias.json"):
        return PROJECT_ROOT / "configs/clinical-readiness.json"
    if len(path.parts) == 1 and path.suffix == ".py":
        return (TESTS_DIR if path.name.startswith("test_") else SOURCE_DIR) / path
    if path.parts and path.parts[0] == "outputs":
        path = Path("results", *path.parts[1:])
    return PROJECT_ROOT / path
