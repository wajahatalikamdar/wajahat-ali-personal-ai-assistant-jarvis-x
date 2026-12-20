from __future__ import annotations

import json
from pathlib import Path

from .config import Settings
from .db import MemoryStore
from .documents import index_path
from .hardware import inspect, recommendation
from .projects import ensure_project
from .research import ResearchError, search_web
from .self_test import run_self_test
from .voice import explain
from .voice_runtime import VoiceUnavailable, transcribe_audio
from .router import ModelRouter
from .tools import open_allowed_app, system_status


class JarvisBrain:
    def __init__(self, settings: Settings | None = None):
        self.settings = settings or Settings.from_environment()
        self.memory = MemoryStore(self.settings.db_path)
        self.router = ModelRouter(self.settings)

    def handle(self, user_text: str) -> str:
        text = user_text.strip()
        if not text:
            return "Please enter a request."
        self.memory.add_message("user", text)
        lower = text.lower()

        if lower in {"help", "commands"}:
            answer = "Commands: remember <text>, memory <query>, project <name>, index <file>, document <query>, research <query>, voice status, transcribe <audio>, hardware, self test, export memory, system status, open <notepad|calculator>, help, quit. Other requests use the configured model."
        elif lower.startswith("remember "):
            item = text[9:].strip()
            self.memory.add_memory(item)
            answer = f"I saved this approved memory: {item}"
        elif lower.startswith("memory "):
            results = self.memory.search_memory(text[7:].strip())
            answer = "No matching memory found." if not results else "\n".join(f"- {r['content']}" for r in results)
        elif lower.startswith("index "):
            try:
                count = index_path(Path(text[6:].strip().strip('"')), self.memory)
                answer = f"Indexed {count} document chunk(s)."
            except (OSError, ValueError) as exc:
                answer = f"Document indexing failed: {exc}"
        elif lower.startswith("project "):
            try:
                path = ensure_project(self.settings.data_dir, text[8:].strip())
                answer = f"Project ready: {path}"
            except ValueError as exc:
                answer = f"Project creation failed: {exc}"
        elif lower.startswith("document "):
            results = self.memory.search_documents(text[9:].strip())
            answer = "No matching document text found." if not results else "\n".join(f"- {r['path']} (chunk {r['chunk_number']}): {r['content']}" for r in results)
        elif lower.startswith("research "):
            try:
                results = search_web(text[9:].strip())
                answer = "No research results found." if not results else "\n".join(f"- {r['title']}\n  {r['url']}" for r in results)
            except ResearchError as exc:
                answer = str(exc)
        elif lower == "export memory":
            answer = json.dumps(self.memory.export_memories(), indent=2)
        elif lower in {"voice status", "check voice"}:
            answer = explain()
        elif lower.startswith("transcribe "):
            try:
                answer = transcribe_audio(Path(text[11:].strip().strip('"')))
            except (VoiceUnavailable, OSError) as exc:
                answer = f"Transcription unavailable: {exc}"
        elif lower in {"self test", "run self test"}:
            report = run_self_test(Path(__file__).parents[1])
            answer = ("Self-test passed.\n" if report.passed else "Self-test failed.\n") + report.output
        elif lower in {"system status", "diagnostics", "check my computer"}:
            answer = json.dumps(system_status(), indent=2)
        elif lower in {"hardware", "hardware scan", "model recommendation"}:
            info = inspect()
            answer = json.dumps({"hardware": info, "recommendation": recommendation(info)}, indent=2)
        elif lower.startswith("open "):
            answer = open_allowed_app(text[5:])
        else:
            memories = self.memory.search_memory(text, limit=5)
            context = "\n".join(m["content"] for m in memories)
            result = self.router.answer(text, context)
            answer = f"[{result.provider}{('/' + result.model) if result.model else ''}]\n{result.text}"

        self.memory.add_message("assistant", answer)
        self.memory.audit("assistant.response", answer[:500])
        return answer
