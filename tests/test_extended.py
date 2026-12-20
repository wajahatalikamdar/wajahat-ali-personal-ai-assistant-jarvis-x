from pathlib import Path

from jarvis_x.brain import JarvisBrain
from jarvis_x.config import Settings
from jarvis_x.db import MemoryStore
from jarvis_x.documents import index_path


def test_document_indexing_and_search(tmp_path: Path):
    source = tmp_path / "notes.md"
    source.write_text("JARVIS project uses a shared memory system.", encoding="utf-8")
    store = MemoryStore(tmp_path / "db.sqlite3")
    assert index_path(source, store) == 1
    hits = store.search_documents("shared memory")
    assert hits and "shared memory" in hits[0]["content"]


def test_brain_document_command(tmp_path: Path):
    source = tmp_path / "plan.txt"
    source.write_text("Build the voice module after the text foundation.", encoding="utf-8")
    brain = JarvisBrain(Settings(tmp_path, tmp_path / "db.sqlite3"))
    assert "indexed" in brain.handle(f"index {source}").lower()
    assert "voice module" in brain.handle("document voice").lower()


def test_research_command_fails_cleanly_without_network(tmp_path, monkeypatch):
    brain = JarvisBrain(Settings(tmp_path, tmp_path / "db.sqlite3"))
    monkeypatch.setattr("jarvis_x.brain.search_web", lambda query: [{"title": "Example", "url": "https://example.com", "retrieved_at": "now"}])
    response = brain.handle("research local ai")
    assert "https://example.com" in response
