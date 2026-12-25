# KRISHI-HELP — Smart Farming Assistant

**Android-first farmer application + responsive web demo for hackathon judging.** Both clients share the same FastAPI backend and SQLite data store. The Android application is the primary product; the web build is included so judges can inspect the project from a laptop browser.

> This repository is an MVP / hackathon prototype. It is not yet a production service or a validated agricultural advisory system. The feature-status document lists what works now and what remains incomplete. Do not present simulator controls, unconnected market data, or unconfigured AI as live services.

## 1. Project overview

KRISHI-HELP aims to make common farm tasks available in one place, without farmers having to search separate websites. The interface is designed mobile-first, with a desktop sidebar for the web demo, mobile navigation, back navigation, and a farmer-friendly green visual system.

### Main modules

| Module | Included in this build | Current limitation |
|---|---|---|
| Farm overview | Dashboard cards for crop records, expenses, equipment and shortcuts | Summary only; no advanced analytics yet |
| Soil health | Save pH, N, P, K and organic-carbon values in SQLite | Manual entry; no PDF/OCR parsing or lab integration |
| Crop records | Add and view farm crop records | No validated crop recommendation engine yet |
| Weather | Current weather from Open-Meteo | Uses default demo coordinates near Hazaribagh; GPS/location selection is not implemented |
| Crop Doctor | Camera/gallery image selection and backend upload | Gemini vision requires an API key; output is a possible assessment, not a confirmed diagnosis |
| Irrigation / IoT | Pump, sprinkler, drip and light simulator controls | Simulator only; no ESP32 or physical equipment is connected |
| Farm finance | Add expenses and calculate recorded expense total | Revenue, profit/loss and advanced reports are not yet implemented |
| Mandi intelligence | Honest connection-status screen and official Agmarknet link | No live mandi API/feed; no market rates are fabricated |
| Farm calendar | Save and list reminders | No push notification or crop-stage schedule engine yet |
| Farmer support | Kisan Call Centre and official portal references | Scheme eligibility and application workflows are not integrated |
| AI Saathi | Language selector, voice input/TTS hooks, common app-navigation and simulator commands | Full natural-language app control is not complete; Gemini API needed for open-ended answers |

### Language support

The language selector contains Hindi, English, Kannada, Telugu, Tamil, Bengali, Marathi, Gujarati, Punjabi and Malayalam. Hindi/Kannada have starter UI labels; other UI labels may fall back to Hindi/English. The selected language is passed to the assistant provider. Actual speech recognition and spoken output depend on Android's installed speech services and language packs. Have native speakers review farming terms before a farmer pilot.

## 2. Architecture

```text
Android app (Expo / React Native) ─┐
                                   ├── FastAPI REST API ── SQLite database
Responsive web (Expo Web) ─────────┘          │
                                              ├── Open-Meteo weather service
                                              └── Optional Gemini AI service
```

- **Client:** React Native + Expo; one App.js source renders on Android and web.
- **API:** Python FastAPI, started by Uvicorn.
- **Database:** SQLite file at `backend/krishi_help.db`, created automatically on first backend startup.
- **Weather:** Open-Meteo current conditions. Internet is required.
- **AI:** Optional Gemini API key stays in the backend `.env`; never put a private key in client code or GitHub.
- **IoT:** Explicitly simulated in this build. Real pump control needs hardware, authenticated communication, electrical protection and qualified installation.

## 3. Requirements for a new Windows computer

Install these before running:

1. **Windows 10/11 64-bit** and internet connection.
2. **Node.js LTS 20 or newer** (includes npm). Download from <https://nodejs.org/>.
3. **Python 3.11 or 3.12 recommended** (3.10+). Download from <https://www.python.org/downloads/> and enable **Add Python to PATH** during installation.
4. **VS Code** (optional but recommended): <https://code.visualstudio.com/>.
5. For Android build only: **Android Studio**, Android SDK, platform tools and a configured emulator or USB-debugging phone: <https://developer.android.com/studio>.

Check installation in PowerShell:

```powershell
node --version
npm --version
python --version
```

If `python` is not recognized, try `py --version`. If Node/Python was just installed, close and reopen PowerShell/VS Code so PATH refreshes.

## 4. Download and run the project on a new system

1. Download and extract the complete ZIP.
2. Open the extracted **`krishi-help`** folder in VS Code (the folder containing `package.json`, `App.js`, `backend` and `start.bat`). Do not open only the parent ZIP folder.
3. In VS Code choose **Terminal → New Terminal**. Confirm the terminal path ends in `\krishi-help`.
4. Run the one-time setup:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\setup.bat
```

`setup.bat` creates `.venv`, installs Python and Node dependencies, and creates `.env` from `.env.example` if it does not exist.

5. Start the integrated local system:

```powershell
.\start.bat
```

This starts the API and web client together. Keep this terminal open while using the app.

6. Open:
   - Web app: <http://localhost:8081>
   - API health: <http://127.0.0.1:8000/api/health>
   - Interactive API docs: <http://127.0.0.1:8000/docs>

To stop both processes, focus the terminal and press **Ctrl+C**.

### If setup fails

Run the diagnostic script and read every `[FAIL]` line:

```powershell
.\check-project.bat
```

It checks tools, required files, installed packages, Python syntax, Expo configuration and (if servers are already running) API/web reachability. It does not silently modify or delete your project. If it reports `Expo Doctor`, it also attempts the Expo compatibility check.

If dependencies are corrupted, close the running app and run:

```powershell
.\repair-dependencies.bat
```

This reinstalls the dependencies using the lockfile when present. It does not delete your source files or database.

## 5. Android phone testing

The Android app and web app share the same backend. For a real phone on the same Wi-Fi as the laptop:

1. Find the laptop's LAN IPv4 address with `ipconfig` (look for the active Wi-Fi adapter's IPv4 Address, e.g. `192.168.1.20`).
2. Edit `.env` and set `EXPO_PUBLIC_API_URL=http://YOUR-LAPTOP-IP:8000`.
3. Restart Expo after changing `.env`.
4. Allow Python/Uvicorn through Windows Firewall on a **private network only** when prompted.
5. The phone and laptop must use the same Wi-Fi. Do not use `127.0.0.1` as the phone's API host; on a phone that points to the phone itself.
6. Start Expo mobile mode with `npm run start:mobile`, scan the QR code using Expo Go if compatible, or use a development build for native voice support.

For native Android build, install Android Studio/SDK first, enable USB debugging or start an emulator, then run:

```powershell
npx expo prebuild --platform android
npx expo run:android
```

A distributable APK can be built with Expo Application Services (EAS) after configuring an Expo account and an HTTPS backend. The APK alone does not include a publicly reachable cloud backend. Do not distribute a local-LAN URL in an APK intended for users outside your Wi-Fi.

## 6. Configure optional Gemini AI

1. Create an API key in Google AI Studio: <https://aistudio.google.com/app/apikey>.
2. Open the root `.env` file (created by setup).
3. Set `GEMINI_API_KEY=your_key_here` and optionally `GEMINI_MODEL=gemini-2.0-flash`.
4. Restart the backend.

Keep `.env` private. Never commit it. Without a key, the assistant still handles its built-in commands, but open-ended answers and crop image assessment are unavailable. AI can be wrong; verify disease/treatment advice with a local KVK/agriculture expert. Do not rely on it for pesticide dosage.

## 7. Useful commands

| Task | Command |
|---|---|
| One-time setup | ``.\setup.bat`` |
| Start API + web | ``.\start.bat`` |
| Run all local checks | ``.\check-project.bat`` |
| Repair dependencies | ``.\repair-dependencies.bat`` |
| Expo mobile dev server | `npm run start:mobile` |
| Android build/run | `npx expo run:android` |
| API only | ``.\.venv\Scripts\python.exe -m uvicorn backend.main:app --host 0.0.0.0 --port 8000 --reload` |
| API documentation | Open `http://127.0.0.1:8000/docs` |

## 8. Data, privacy and safety

- SQLite data is stored locally in `backend/krishi_help.db`. Back up this file before moving systems or reinstalling.
- This MVP has no farmer login or per-user access control. Do not expose the API publicly or store sensitive personal information.
- Weather uses a default demo location; it is not guaranteed to represent the farmer's field.
- Mandi prices are intentionally not shown until a verified source is connected.
- Equipment status is a simulator only. Never wire a pump directly to a microcontroller pin. Real deployment needs a correctly rated contactor/relay, overload protection, enclosure, emergency stop, authenticated device communication and a qualified electrician.
- No offline synchronization, production backups, audit trail or cloud hosting is included yet.

## 9. Suggested next development milestones

1. Add farmer profile, consent, secure authentication and farm/location management.
2. Add GPS permission and location-aware weather with source/time display.
3. Add reviewed native translations for all supported languages and validate voice commands with farmers.
4. Expand assistant intent handling so it can perform confirmed actions across every module, with confirmation before risky actions.
5. Connect verified Agmarknet/data.gov.in market data and show source, market, unit and timestamp.
6. Add crop calendar logic reviewed by local agriculture experts.
7. Add image-model evaluation and expert-reviewed crop disease dataset.
8. Add authenticated ESP32/MQTT integration with physical safety interlocks.
9. Add revenue/profit analytics, storage advisory, offline sync and automated tests.
10. Deploy one secure HTTPS API and distribute the Android APK.

## 10. Repository structure

```text
krishi-help/
├── App.js                    # Shared Android + web UI
├── app.json                  # Expo app configuration
├── package.json              # JavaScript dependencies and scripts
├── babel.config.js            # Expo Babel preset
├── .env.example               # Safe environment template
├── setup.bat                  # First-time Windows setup
├── start.bat                  # One launcher for API + web
├── check-project.bat          # Diagnostic checks
├── repair-dependencies.bat    # Dependency repair
├── src/
│   ├── api.js                 # API client
│   └── languages.js           # Language labels
├── backend/
│   ├── main.py                # FastAPI routes
│   ├── assistant.py           # Assistant commands and optional Gemini
│   ├── database.py            # SQLite schema and connection
│   ├── config.py              # Backend environment config
│   └── requirements.txt       # Python dependencies
└── docs/
    ├── ARCHITECTURE.md
    ├── FEATURE_STATUS.md
    ├── LOCAL_LANGUAGES.md
    └── UI_UPGRADE.md
```

## License / attribution
This package is provided as a hackathon starter/prototype. Review dependency licenses and add a project license before public commercial distribution.
