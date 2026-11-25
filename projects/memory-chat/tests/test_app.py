import pytest
from app import answer, forget, remember, retrieve


def test_persistence_retrieval_and_delete(tmp_path):
    db = tmp_path / "memory.db"
    remember("Prefers concise reports", "user-stated", path=db)
    assert retrieve("concise reports", db)[0][3] == "user-stated"
    forget(retrieve("concise", db)[0][0], db)
    assert retrieve("concise", db) == []


def test_sensitive_memory_requires_consent(tmp_path):
    with pytest.raises(PermissionError):
        remember("health detail", "user-stated", "sensitive", path=tmp_path / "m.db")
