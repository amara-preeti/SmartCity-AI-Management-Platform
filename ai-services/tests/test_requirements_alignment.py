"""Verify ai-services dependency pins align with backend FastAPI/Pydantic versions."""
from pathlib import Path


def test_ai_requirements_align_with_pydantic_v2():
    req = (Path(__file__).resolve().parent.parent / "requirements.txt").read_text(encoding="utf-8")
    assert "fastapi==0.115.0" in req
    assert "pydantic==2.9.2" in req
    assert "passlib" not in req
