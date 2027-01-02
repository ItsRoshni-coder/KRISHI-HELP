# KRISHI-HELP — Browser Edition

A hardware-free smart agriculture dashboard built with **HTML, CSS and vanilla JavaScript**. It runs directly in a modern browser and stores farmer-entered records in `localStorage`.

## Included modules
- Dashboard with farm summary and finance chart
- Soil report notebook (manual lab values)
- Crop Doctor symptom checklist, camera capture and image upload
- Live weather and 5-day forecast using Open-Meteo
- Crop register and farm activity calendar
- Irrigation volume estimator and saved planning records (no device control)
- Farm expense and crop sales ledger
- Mandi price notebook (manual observations; not live rates)
- Crop storage inventory and post-harvest reminders
- Farmer support resources and locally saved questions
- Rule-based farmer assistant (not a connected generative AI model)
- OpenStreetMap / Leaflet location map

## Explicitly removed
No ESP32, Arduino, physical sensors, relays, motors, pumps, MQTT, IoT automation, hardware telemetry or remote equipment controls are included.

## Run locally on Windows
1. Extract the project folder if downloaded as ZIP.
2. Open `index.html` in Chrome or Edge. For camera and geolocation permissions, use localhost or HTTPS.
3. Recommended: open the folder in VS Code and run it with the **Live Server** extension, then visit the localhost URL shown by the extension.

No package installation, build step, backend or API key is required. Internet is required for the weather API, map tiles, Leaflet CDN and Google Fonts. Other local records remain available in the browser.

## Data and limitations
- Farmer records are stored in browser `localStorage`; clearing browser site data can remove them. This is a single-device demo and does not provide accounts, cloud sync, encryption or multi-user isolation.
- Weather is fetched from Open-Meteo. Availability depends on internet and the provider.
- Mandi values are manual notes only. No live market price integration is configured.
- Crop Doctor supports camera/image capture and symptom notes, but does not run a validated computer-vision disease model. It must not be treated as a diagnosis.
- Assistant replies are rule-based guidance, not generative AI or expert advice.
- The map shows a Bhagalpur reference point or browser location only. It does not show verified soil, disease or crop-distribution heatmaps.
- Irrigation calculations are approximate planning estimates and do not operate any equipment.

## Project files
- `index.html` — page structure and CDN references
- `style.css` — responsive interface styles
- `app.js` — navigation, local data, forms, calculations, weather, map and camera logic

## Testing status
The project files are provided for local browser testing. Actual browser permissions, network APIs and device-specific behavior should be tested on the target machine before a public demonstration. No deployment or GitHub push is claimed.
