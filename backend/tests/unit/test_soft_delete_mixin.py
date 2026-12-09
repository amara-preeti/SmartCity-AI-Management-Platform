"""Tests for SoftDeleteMixin behavior."""
from app.core.database import SoftDeleteMixin


class DummyRecord(SoftDeleteMixin):
    deleted_at = None


def test_soft_delete_mixin_marks_deleted_at():
    rec = DummyRecord()
    assert rec.is_deleted is False
    rec.soft_delete()
    assert rec.is_deleted is True
    assert rec.deleted_at.tzinfo is not None
