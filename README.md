# Wajahat Ali's Personal AI Assistant — JARVIS X

Wajahat Ali's Personal AI Assistant — JARVIS X is a Tony Stark–inspired, local-first personal AI assistant. It has one central brain, shared SQLite memory, an optional Ollama adapter, safe allow-listed tools, diagnostics, a CLI, and an optional PySide6 desktop shell.

This repository is a tested local-first release candidate. It is not the finished multi-device ecosystem: Android, public remote administration, unrestricted automation, and autonomous production self-modification are intentionally not included.

## Requirements

- Windows 10 22H2+ or Linux for development
- Python 3.10+
- Optional: Ollama for local model responses
- Optional: PySide6 for the desktop UI

## Install

```powershell
cd jarvis-x
py -m venv .venv
.\.venv\Scripts\Activate.ps1
py -m pip install -e ".[test,ui]"
```

On Linux/macOS, use `python3 -m venv .venv` and `source .venv/bin/activate`.

## Run

```powershell
jarvis-x
jarvis-x-ui
pytest -q
```

The CLI supports these safe commands without Ollama:

- `help`
- `remember <text>`
- `memory <query>`
- `system status`
- `open <allow-listed application>`
- `quit`

If Ollama is running at `http://localhost:11434`, JARVIS X can use its selected model for general conversation. It does not download models automatically.

Use `hardware` in the CLI to inspect the current computer and receive a conservative local-model recommendation. The project does not assume a GPU or enough RAM for a large model.

## Safety model

Tools are allow-listed. File deletion, arbitrary shell commands, remote access, credential use, and unattended repair are not implemented. The activity log records model calls, memory changes, tool calls, and errors.

## Development status

- [x] Central brain and intent routing
- [x] Local SQLite memory
- [x] Ollama detection and adapter
- [x] Safe system diagnostics
- [x] Allow-listed application opening
- [x] CLI
- [x] Optional desktop UI shell
- [x] Automated tests
- [x] Local text/Markdown/CSV document indexing and search
- [x] Web research adapter with source links and retrieval timestamps
- [x] Voice capability detection without automatic downloads
- [x] Safe self-test report engine
- [x] Optional faster-whisper transcription adapter
- [x] Optional Piper speech-generation adapter
- [x] Project workspace creation
- [x] Windows build/validation script
- [x] Hardware scan and conservative model recommendation
- [ ] Voice input/output
- [ ] Document indexing
- [ ] Web research with citations
- [ ] Self-improvement worktree and regression engine
- [ ] Remote diagnostics
- [ ] Android companion

## Release boundary

The included features are functional and tested. Features marked as unchecked are not shipped and should not be enabled by copying in unreviewed third-party code. The GitHub Actions workflow runs the test suite on supported Python versions.
