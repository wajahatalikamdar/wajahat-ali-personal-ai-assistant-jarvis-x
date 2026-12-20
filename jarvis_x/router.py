from __future__ import annotations

import json
import urllib.error
import urllib.request
from dataclasses import dataclass

from .config import Settings


@dataclass
class ModelResult:
    text: str
    provider: str
    model: str | None
    live: bool = False


class ModelRouter:
    def __init__(self, settings: Settings):
        self.settings = settings

    def ollama_status(self) -> dict:
        try:
            req = urllib.request.Request(f"{self.settings.ollama_url}/api/tags")
            with urllib.request.urlopen(req, timeout=2) as response:
                data = json.loads(response.read().decode("utf-8"))
            models = [m.get("name", "") for m in data.get("models", [])]
            return {"available": True, "models": models}
        except (OSError, urllib.error.URLError, json.JSONDecodeError):
            return {"available": False, "models": []}

    def answer(self, prompt: str, context: str = "") -> ModelResult:
        if self.settings.mode != "online":
            status = self.ollama_status()
            if status["available"] and self.settings.ollama_model in status["models"]:
                payload = json.dumps({
                    "model": self.settings.ollama_model,
                    "prompt": f"You are JARVIS X, a concise and safe personal assistant.\nContext:\n{context}\nUser:\n{prompt}",
                    "stream": False,
                }).encode()
                try:
                    req = urllib.request.Request(
                        f"{self.settings.ollama_url}/api/generate",
                        data=payload,
                        headers={"Content-Type": "application/json"},
                        method="POST",
                    )
                    with urllib.request.urlopen(req, timeout=90) as response:
                        data = json.loads(response.read().decode("utf-8"))
                    return ModelResult(data.get("response", ""), "ollama", self.settings.ollama_model)
                except (OSError, urllib.error.URLError, json.JSONDecodeError):
                    pass
        return ModelResult(
            "JARVIS X can handle memory, diagnostics, and safe local tools now. Ollama is unavailable or the selected model is not installed.",
            "offline-fallback",
            None,
        )
