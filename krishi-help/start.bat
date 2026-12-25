@echo off
setlocal
cd /d "%~dp0"
title KRISHI-HELP - API + Web
if not exist node_modules\expo\package.json (
  echo [INFO] Frontend dependencies missing. Running npm install...
  call npm install || (echo [FAIL] npm install failed. Run .\setup.bat & pause & exit /b 1)
)
if not exist .venv\Scripts\python.exe (
  echo [INFO] Python environment missing. Run .\setup.bat first.
  pause
  exit /b 1
)
if not exist .env copy .env.example .env >nul
echo Starting KRISHI-HELP API and web app together...
echo Web: http://localhost:8081
echo API: http://127.0.0.1:8000/api/health
echo API docs: http://127.0.0.1:8000/docs
echo Keep this window open. Press Ctrl+C to stop both.
call npm start
pause
