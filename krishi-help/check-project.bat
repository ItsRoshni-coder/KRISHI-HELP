@echo off
setlocal
cd /d "%~dp0"
where powershell >nul 2>nul || (echo PowerShell is required & pause & exit /b 1)
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0scripts\check-project.ps1"
set RESULT=%ERRORLEVEL%
echo.
if "%RESULT%"=="0" (echo [RESULT] No blocking issue detected by available checks.) else (echo [RESULT] One or more checks failed. Read the FAIL lines above.)
pause
exit /b %RESULT%
