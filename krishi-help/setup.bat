@echo off
setlocal
cd /d "%~dp0"
echo =============================================
echo KRISHI-HELP - First Time Setup
echo =============================================
where node >nul 2>nul || (echo [FAIL] Node.js not found. Install Node.js 20+ from https://nodejs.org/ & pause & exit /b 1)
where npm >nul 2>nul || (echo [FAIL] npm not found. Reinstall Node.js LTS. & pause & exit /b 1)
where python >nul 2>nul || (echo [FAIL] Python not found. Install Python 3.10+ and enable Add Python to PATH. & pause & exit /b 1)
node -e "const v=+process.versions.node.split('.')[0];if(v<20){console.error('Node 20+ required; found '+process.version);process.exit(1)}else console.log('Node '+process.version+' OK')" || (pause & exit /b 1)
if not exist .venv (
  echo [SETUP] Creating Python virtual environment...
  python -m venv .venv || (echo [FAIL] Could not create .venv & pause & exit /b 1)
)
echo [SETUP] Updating pip...
.venv\Scripts\python.exe -m pip install --upgrade pip || (echo [FAIL] pip update failed & pause & exit /b 1)
echo [SETUP] Installing backend packages...
.venv\Scripts\python.exe -m pip install -r backend\requirements.txt || (echo [FAIL] Python dependencies failed & pause & exit /b 1)
echo [SETUP] Installing frontend packages...
npm install || (echo [FAIL] npm install failed. Check internet and run .\repair-dependencies.bat & pause & exit /b 1)
if not exist .env copy .env.example .env >nul
echo.
echo [PASS] Setup completed.
echo Next: run .\check-project.bat and then .\start.bat
pause
