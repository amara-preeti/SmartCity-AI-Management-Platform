"""Smoke test verifying Alembic initial migration revision chain."""
import importlib.util
from pathlib import Path


def test_initial_alembic_migration_loads_cleanly():
    mig_path = Path(__file__).resolve().parents[2] / "alembic" / "versions" / "0001_initial_schema.py"
    assert mig_path.exists()
    spec = importlib.util.spec_from_file_location("m0001", mig_path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    assert mod.revision == "0001_initial_schema"
    assert mod.down_revision is None
    assert callable(mod.upgrade) and callable(mod.downgrade)
