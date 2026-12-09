"""Verify backend/requirements.txt has no duplicate packages and pins bcrypt."""
from pathlib import Path


def test_requirements_has_unique_packages_and_bcrypt():
    lines = [
        line.strip()
        for line in (Path(__file__).resolve().parents[2] / "requirements.txt").read_text(encoding="utf-8").splitlines()
        if line.strip() and not line.strip().startswith("#")
    ]
    pkg_names = [line.split("==")[0].split(">=")[0].split("[")[0].lower() for line in lines]
    assert len(pkg_names) == len(set(pkg_names))
    assert "bcrypt" in pkg_names
