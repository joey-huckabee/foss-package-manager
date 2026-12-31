import tomllib
from pathlib import Path

import foss_package_manager

PYPROJECT = Path(__file__).resolve().parent.parent / "pyproject.toml"


def test_version_matches_pyproject() -> None:
    project = tomllib.loads(PYPROJECT.read_text(encoding="utf-8"))["project"]
    assert foss_package_manager.__version__ == project["version"]
