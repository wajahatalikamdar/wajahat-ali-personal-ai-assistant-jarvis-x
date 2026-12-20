from __future__ import annotations

import os
import platform
import shutil
import subprocess
from pathlib import Path


ALLOWED_APPS = {
    "notepad": ["notepad.exe"],
    "calculator": ["calc.exe"],
}


def system_status() -> dict:
    disk = shutil.disk_usage(Path.home())
    return {
        "os": platform.platform(),
        "python": platform.python_version(),
        "cpu_count": os.cpu_count(),
        "home_free_gb": round(disk.free / (1024**3), 2),
        "home_total_gb": round(disk.total / (1024**3), 2),
    }


def open_allowed_app(name: str) -> str:
    key = name.strip().lower()
    if key not in ALLOWED_APPS:
        return f"Blocked: '{name}' is not in the allow-list."
    try:
        subprocess.Popen(ALLOWED_APPS[key], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        return f"Opened {key}."
    except OSError as exc:
        return f"Could not open {key}: {exc}"
