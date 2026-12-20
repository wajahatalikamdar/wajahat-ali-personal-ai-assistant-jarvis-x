from __future__ import annotations

import subprocess
import tempfile
from pathlib import Path


class VoiceUnavailable(RuntimeError):
    pass


def transcribe_audio(audio_path: Path, model_size: str = "small", language: str | None = None) -> str:
    try:
        from faster_whisper import WhisperModel
    except ImportError as exc:
        raise VoiceUnavailable("Install faster-whisper to enable offline speech recognition.") from exc
    model = WhisperModel(model_size, device="cpu", compute_type="int8")
    segments, _ = model.transcribe(str(audio_path), language=language, vad_filter=True)
    return " ".join(segment.text.strip() for segment in segments).strip()


def synthesize_speech(text: str, output_path: Path, voice_model: Path | None = None) -> Path:
    if not text.strip():
        raise ValueError("Text-to-speech text cannot be empty.")
    command = ["piper", "--output_file", str(output_path)]
    if voice_model:
        command.extend(["--model", str(voice_model)])
    try:
        subprocess.run(command, input=text, text=True, capture_output=True, check=True, timeout=60)
    except FileNotFoundError as exc:
        raise VoiceUnavailable("Install Piper and download a compatible voice model to enable offline speech.") from exc
    except subprocess.CalledProcessError as exc:
        raise VoiceUnavailable(exc.stderr.strip() or "Piper failed to synthesize speech.") from exc
    return output_path
