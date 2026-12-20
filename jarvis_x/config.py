from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class Settings:
    data_dir: Path
    db_path: Path
    mode: str = "automatic"
    ollama_url: str = "http://127.0.0.1:11434"
    ollama_model: str = "qwen3.5:2b"

    @classmethod
    def from_environment(cls, root: Path | None = None) -> "Settings":
        base = Path(root or os.getenv("JARVIS_X_DATA_DIR", Path.cwd() / "data"))
        base.mkdir(parents=True, exist_ok=True)
        mode = os.getenv("JARVIS_X_MODE", "automatic").lower()
        if mode not in {"local-only", "automatic", "online"}:
            mode = "automatic"
        return cls(
            data_dir=base,
            db_path=base / "jarvis_x.sqlite3",
            mode=mode,
            ollama_url=os.getenv("JARVIS_X_OLLAMA_URL", "http://127.0.0.1:11434").rstrip("/"),
            ollama_model=os.getenv("JARVIS_X_OLLAMA_MODEL", "qwen3.5:2b"),
        )
