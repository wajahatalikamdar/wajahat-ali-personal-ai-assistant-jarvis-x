from pathlib import Path

from jarvis_x.brain import JarvisBrain
from jarvis_x.config import Settings
from jarvis_x.db import MemoryStore
from jarvis_x.tools import system_status


def settings(tmp_path: Path) -> Settings:
    return Settings(data_dir=tmp_path, db_path=tmp_path / "test.sqlite3")


def test_memory_round_trip(tmp_path):
    store = MemoryStore(tmp_path / "memory.sqlite3")
    store.add_memory("My preferred language is English")
    assert store.search_memory("preferred language")[0]["content"].startswith("My preferred")


def test_brain_remember_and_search(tmp_path):
    brain = JarvisBrain(settings(tmp_path))
    assert "saved" in brain.handle("remember Buy a microphone")
    assert "microphone" in brain.handle("memory microphone")


def test_diagnostics_is_structured(tmp_path):
    brain = JarvisBrain(settings(tmp_path))
    response = brain.handle("system status")
    assert "python" in response
    assert "cpu_count" in response


def test_fallback_is_safe_when_ollama_missing(tmp_path):
    brain = JarvisBrain(settings(tmp_path))
    response = brain.handle("What can you do?")
    assert "JARVIS X" in response


def test_system_status_has_disk_data():
    result = system_status()
    assert result["home_total_gb"] > 0
