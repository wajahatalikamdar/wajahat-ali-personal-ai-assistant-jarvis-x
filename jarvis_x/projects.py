from __future__ import annotations

from pathlib import Path


def ensure_project(root: Path, name: str) -> Path:
    safe = "".join(ch for ch in name.strip() if ch.isalnum() or ch in "-_ ").strip()
    if not safe:
        raise ValueError("Project name must contain letters or numbers.")
    path = root / "projects" / safe.replace(" ", "-").lower()
    path.mkdir(parents=True, exist_ok=True)
    return path
