# Architecture

- Android and responsive web use the same Expo / React Native UI source.
- FastAPI exposes the REST API.
- SQLite stores records in `backend/krishi_help.db` on the machine hosting the API.
- `start.bat` coordinates API and web development processes from one launcher.
- The Android app calls the same API using `EXPO_PUBLIC_API_URL`.
- Gemini credentials are read only by the backend from `.env`; do not bundle secrets into the client.
- A public APK needs an HTTPS-reachable deployed backend. A local laptop API is only for same-Wi-Fi development.
