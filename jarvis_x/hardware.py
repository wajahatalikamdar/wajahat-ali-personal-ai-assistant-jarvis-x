from __future__ import annotations

import os
import platform
import shutil
from pathlib import Path


def inspect() -> dict:
    total_ram_gb = None
    try:
        if platform.system() == "Linux":
            mem = Path("/proc/meminfo").read_text()
            kb = int(next(line.split()[1] for line in mem.splitlines() if line.startswith("MemTotal:")))
            total_ram_gb = round(kb / 1024 / 1024, 1)
    except (OSError, StopIteration, ValueError):
        pass
    disk = shutil.disk_usage(Path.home())
    return {
        "os": platform.platform(),
        "cpu": platform.processor() or "unknown",
        "cpu_count": os.cpu_count(),
        "ram_gb": total_ram_gb,
        "free_disk_gb": round(disk.free / (1024**3), 1),
    }


def recommendation(info: dict) -> str:
    ram = info.get("ram_gb")
    if ram is None:
        return "Hardware RAM was not detected. Start with a small quantized model only after measuring the computer."
    if ram < 8:
        return "Use offline fallback or cloud mode. Do not run a local language model by default."
    if ram < 16:
        return "Use a small 2B–4B quantized local model and avoid simultaneous indexing or voice workloads."
    if ram < 32:
        return "Use a small or medium quantized local model. Keep one model loaded at a time."
    return "The computer can likely support medium local models, subject to GPU and storage checks."
