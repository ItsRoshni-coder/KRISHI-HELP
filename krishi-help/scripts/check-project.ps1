$ErrorActionPreference = 'Continue'
$script:Failures = 0
$script:Warnings = 0
function Pass($m) { Write-Host "[PASS] $m" -ForegroundColor Green }
function Fail($m) { Write-Host "[FAIL] $m" -ForegroundColor Red; $script:Failures++ }
function Warn($m) { Write-Host "[WARN] $m" -ForegroundColor Yellow; $script:Warnings++ }
function Section($m) { Write-Host "`n=== $m ===" -ForegroundColor Cyan }
Set-Location (Split-Path -Parent $PSScriptRoot)
$root = Get-Location
Section 'Project files'
$required = @('package.json','App.js','app.json','babel.config.js','src/api.js','src/languages.js','backend/main.py','backend/assistant.py','backend/database.py','backend/requirements.txt','start.bat')
foreach ($f in $required) { if (Test-Path $f) { Pass "Found $f" } else { Fail "Missing $f" } }
Section 'Runtime versions'
try { $node = (node --version 2>$null); if ($LASTEXITCODE -eq 0) { $major=[int](($node -replace '^v','').Split('.')[0]); if ($major -ge 20) { Pass "Node.js $node" } else { Fail "Node.js 20+ required; found $node" } } else { Fail 'Node.js not found in PATH' } } catch { Fail 'Node.js not found in PATH' }
try { $npm = npm --version 2>$null; if ($LASTEXITCODE -eq 0) { Pass "npm $npm" } else { Fail 'npm not found' } } catch { Fail 'npm not found' }
$pyCmd = $null
if (Test-Path '.venv/Scripts/python.exe') { $pyCmd = (Resolve-Path '.venv/Scripts/python.exe').Path; Pass 'Project virtual environment exists' }
elseif (Get-Command python -ErrorAction SilentlyContinue) { $pyCmd='python'; Warn 'Using system Python; recommended to run setup.bat to create .venv' }
else { Fail 'Python not found. Install Python 3.10+ and run setup.bat' }
if ($pyCmd) { $pv = & $pyCmd --version 2>&1; if ($LASTEXITCODE -eq 0) { $v = [version](($pv -replace 'Python ','') + '.0'); if ($v.Major -ge 3 -and $v.Minor -ge 10) { Pass "$pv" } else { Fail "Python 3.10+ required; found $pv" } } }
Section 'JavaScript dependencies and Expo config'
if (Test-Path 'node_modules') {
  $mods = @('expo','react','react-native','react-native-web','babel-preset-expo','concurrently','expo-image-picker','expo-speech')
  foreach ($m in $mods) { if (Test-Path "node_modules/$m/package.json") { Pass "Installed npm package: $m" } else { Fail "Missing npm package: $m - run npm install" } }
  try { npm ls --depth=0 *> $null; if ($LASTEXITCODE -eq 0) { Pass 'npm dependency tree has no reported missing/invalid top-level packages' } else { Warn 'npm ls reports dependency issues; run repair-dependencies.bat and inspect npm output' } } catch { Warn 'Could not run npm ls' }
  try { npx expo config --type public *> $null; if ($LASTEXITCODE -eq 0) { Pass 'Expo app configuration parses' } else { Fail 'Expo config validation failed; run npx expo config --type public for details' } } catch { Warn 'Expo CLI config check could not run' }
} else { Fail 'node_modules folder missing. Run setup.bat' }
Section 'Python backend'
if ($pyCmd) {
  & $pyCmd -m compileall -q backend
  if ($LASTEXITCODE -eq 0) { Pass 'Backend Python files compile' } else { Fail 'Python syntax check failed; see compileall output' }
  & $pyCmd -c "import fastapi, uvicorn, httpx, multipart, dotenv; print('FastAPI/backend imports OK')" 2>&1
  if ($LASTEXITCODE -eq 0) { Pass 'Backend dependency imports' } else { Fail 'Backend imports failed; run repair-dependencies.bat' }
}
Section 'Live local services (optional)'
try { $h=Invoke-RestMethod -Uri 'http://127.0.0.1:8000/api/health' -TimeoutSec 3; if ($h.status -eq 'ok') { Pass 'Backend health endpoint responds' } else { Warn 'Backend responded but returned an unexpected health payload' } } catch { Warn 'Backend is not running now; start it with start.bat to test the API' }
try { $w=Invoke-WebRequest -Uri 'http://localhost:8081' -TimeoutSec 3 -UseBasicParsing; if ($w.StatusCode -eq 200) { Pass 'Expo web server responds on port 8081' } else { Warn "Web server returned HTTP $($w.StatusCode)" } } catch { Warn 'Web server is not running now; start it with start.bat to test the web UI' }
Section 'Optional environment setup'
if (Test-Path '.env') { Pass '.env exists' } else { Warn '.env not found; setup/start creates it from .env.example. Gemini AI stays unavailable until a key is configured.' }
if (Test-Path 'backend/krishi_help.db') { Pass 'SQLite database exists (existing records retained)' } else { Warn 'SQLite database will be created automatically on first backend startup' }
Write-Host "`n========================================"
Write-Host "CHECK SUMMARY: $($script:Failures) FAIL | $($script:Warnings) WARN"
Write-Host '========================================'
if ($script:Failures -gt 0) { exit 1 } else { exit 0 }
