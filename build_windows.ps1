$ErrorActionPreference = "Stop"
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install --upgrade pip
.\.venv\Scripts\python.exe -m pip install -e ".[ui,voice,test]"
.\.venv\Scripts\python.exe -m pytest -q
Write-Host "JARVIS X validation completed. Use pyinstaller separately after reviewing dependencies."
