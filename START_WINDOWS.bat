@echo off
cd /d "%~dp0"
if not exist ".venv\Scripts\python.exe" (
  python -m venv .venv || goto failed
)
".venv\Scripts\python.exe" -c "import flask" 2>nul || ".venv\Scripts\python.exe" -m pip install -r requirements.txt || goto failed
echo Open http://127.0.0.1:5000 in your browser when the server starts.
".venv\Scripts\python.exe" app.py
if errorlevel 1 goto failed
exit /b
:failed
echo Check Python installation, internet connection and the error above.
pause
