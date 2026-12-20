from __future__ import annotations

import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path


@dataclass
class TestReport:
    passed: bool
    output: str


def run_self_test(project_root: Path) -> TestReport:
    command = [sys.executable, "-m", "pytest", "-q", "--ignore=tests/test_operations.py"]
    try:
        result = subprocess.run(command, cwd=project_root, capture_output=True, text=True, timeout=120)
    except (OSError, subprocess.TimeoutExpired) as exc:
        return TestReport(False, f"Self-test could not complete: {exc}")
    output = (result.stdout + "\n" + result.stderr).strip()
    return TestReport(result.returncode == 0, output)
