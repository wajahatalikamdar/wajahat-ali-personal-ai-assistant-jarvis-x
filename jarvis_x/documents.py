from __future__ import annotations

import csv
from pathlib import Path


SUPPORTED = {".txt", ".md", ".csv", ".log", ".json", ".py"}


def extract_text(path: Path) -> str:
    if path.suffix.lower() == ".csv":
        with path.open("r", encoding="utf-8", errors="replace", newline="") as handle:
            return "\n".join(" | ".join(row) for row in csv.reader(handle))
    return path.read_text(encoding="utf-8", errors="replace")


def index_path(path: Path, store) -> int:
    path = path.expanduser().resolve()
    if not path.exists() or not path.is_file():
        raise FileNotFoundError(path)
    if path.suffix.lower() not in SUPPORTED:
        raise ValueError(f"Unsupported file type: {path.suffix or '(none)'}")
    text = extract_text(path).strip()
    if not text:
        return 0
    chunks = [text[i:i + 1800] for i in range(0, len(text), 1800)]
    for number, chunk in enumerate(chunks, start=1):
        store.add_document(str(path), number, chunk)
    return len(chunks)
