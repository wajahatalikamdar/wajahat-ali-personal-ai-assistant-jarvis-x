from pathlib import Path

import pytest

from jarvis_x.projects import ensure_project
from jarvis_x.voice_runtime import VoiceUnavailable, transcribe_audio


def test_project_path_is_safe(tmp_path: Path):
    path = ensure_project(tmp_path, "My Robotics Project")
    assert path.name == "my-robotics-project"
    assert path.is_dir()


def test_empty_audio_path_reports_missing_voice_dependency(tmp_path: Path):
    with pytest.raises((VoiceUnavailable, FileNotFoundError)):
        transcribe_audio(tmp_path / "missing.wav")
