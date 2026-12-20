# Security policy

JARVIS X is local-first and intentionally conservative. It does not implement arbitrary shell execution, credential extraction, silent screen capture, public remote administration, or automatic destructive repair.

Do not place API keys in source files. Use environment variables or the operating system's credential store. Review every tool permission before enabling it. Treat downloaded models, document files, and plugins as untrusted inputs.

Security reports should include the affected version, operating system, reproduction steps, and whether private data was exposed. Do not publish private credentials or personal documents in an issue.
