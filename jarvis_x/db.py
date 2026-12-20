from __future__ import annotations

import sqlite3
from datetime import datetime, timezone
from pathlib import Path


def now() -> str:
    return datetime.now(timezone.utc).isoformat()


class MemoryStore:
    def __init__(self, path: Path):
        self.path = path
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self._init_schema()

    def _connect(self):
        con = sqlite3.connect(self.path)
        con.row_factory = sqlite3.Row
        return con

    def _init_schema(self):
        with self._connect() as con:
            con.executescript("""
            CREATE TABLE IF NOT EXISTS conversations (
                id INTEGER PRIMARY KEY, role TEXT NOT NULL, content TEXT NOT NULL,
                created_at TEXT NOT NULL
            );
            CREATE TABLE IF NOT EXISTS memories (
                id INTEGER PRIMARY KEY, content TEXT NOT NULL, source TEXT NOT NULL,
                created_at TEXT NOT NULL
            );
            CREATE TABLE IF NOT EXISTS audit_events (
                id INTEGER PRIMARY KEY, event_type TEXT NOT NULL, detail TEXT NOT NULL,
                created_at TEXT NOT NULL
            );
            CREATE TABLE IF NOT EXISTS documents (
                id INTEGER PRIMARY KEY, path TEXT NOT NULL, chunk_number INTEGER NOT NULL,
                content TEXT NOT NULL, created_at TEXT NOT NULL
            );
            """)

    def add_message(self, role: str, content: str):
        with self._connect() as con:
            con.execute("INSERT INTO conversations(role, content, created_at) VALUES (?, ?, ?)", (role, content, now()))

    def recent_messages(self, limit: int = 12):
        with self._connect() as con:
            rows = con.execute("SELECT role, content, created_at FROM conversations ORDER BY id DESC LIMIT ?", (limit,)).fetchall()
        return list(reversed([dict(r) for r in rows]))

    def add_memory(self, content: str, source: str = "user"):
        with self._connect() as con:
            con.execute("INSERT INTO memories(content, source, created_at) VALUES (?, ?, ?)", (content, source, now()))
        self.audit("memory.add", content)

    def search_memory(self, query: str, limit: int = 10):
        terms = [t for t in query.lower().split() if t]
        with self._connect() as con:
            rows = con.execute("SELECT id, content, source, created_at FROM memories ORDER BY id DESC").fetchall()
        scored = []
        for row in rows:
            score = sum(term in row["content"].lower() for term in terms)
            if score:
                scored.append((score, dict(row)))
        return [item for _, item in sorted(scored, key=lambda x: (-x[0], -x[1]["id"]))[:limit]]

    def audit(self, event_type: str, detail: str):
        with self._connect() as con:
            con.execute("INSERT INTO audit_events(event_type, detail, created_at) VALUES (?, ?, ?)", (event_type, detail, now()))

    def add_document(self, path: str, chunk_number: int, content: str):
        with self._connect() as con:
            con.execute("INSERT INTO documents(path, chunk_number, content, created_at) VALUES (?, ?, ?, ?)", (path, chunk_number, content, now()))

    def search_documents(self, query: str, limit: int = 10):
        terms = [t for t in query.lower().split() if t]
        with self._connect() as con:
            rows = con.execute("SELECT id, path, chunk_number, content, created_at FROM documents ORDER BY id DESC").fetchall()
        matches = []
        for row in rows:
            score = sum(term in row["content"].lower() for term in terms)
            if score:
                matches.append((score, dict(row)))
        return [item for _, item in sorted(matches, key=lambda x: (-x[0], -x[1]["id"]))[:limit]]

    def export_memories(self) -> list[dict]:
        with self._connect() as con:
            return [dict(row) for row in con.execute("SELECT id, content, source, created_at FROM memories ORDER BY id").fetchall()]
