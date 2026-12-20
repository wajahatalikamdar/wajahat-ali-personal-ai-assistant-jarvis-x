from __future__ import annotations

import importlib.util
import shutil


def capability_status() -> dict:
    return {
        "speech_to_text_library": importlib.util.find_spec("faster_whisper") is not None,
        "text_to_speech_command": shutil.which("piper") is not None,
        "microphone_integration": importlib.util.find_spec("sounddevice") is not None,
        "downloads_performed": False,
    }


def explain() -> str:
    status = capability_status()
    stt = "available" if status["speech_to_text_library"] else "not installed"
    tts = "available" if status["text_to_speech_command"] else "not detected"
    mic = "available" if status["microphone_integration"] else "not installed"
    return f"Voice status: speech-to-text {stt}; text-to-speech {tts}; microphone integration {mic}. No models or packages were downloaded."
