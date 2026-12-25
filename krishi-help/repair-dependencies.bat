@echo off
setlocal
cd /d "%~dp0"
echo Repairing project dependencies without deleting source or database...
if not exist .venv python -m venv .venv
.venv\Scripts\python.exe -m pip install -r backend\requirements.txt || (echo [FAIL] Python dependency repair failed & pause & exit /b 1)
npm install || (echo [FAIL] npm dependency repair failed & pause & exit /b 1)
echo [PASS] Dependency repair finished. Now run .\check-project.bat
pause
