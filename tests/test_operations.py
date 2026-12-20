from pathlib import Path

from jarvis_x.self_test import run_self_test
from jarvis_x.voice import capability_status


def test_voice_status_is_explicit():
    status = capability_status()
    assert status["downloads_performed"] is False
    assert set(status) == {"speech_to_text_library", "text_to_speech_command", "microphone_integration", "downloads_performed"}


def test_self_test_passes_for_project():
    report = run_self_test(Path(__file__).parents[1])
    assert report.passed, report.output
