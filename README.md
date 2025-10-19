# AI-Powered Signed Multiplier Visualizer

An educational full-stack project that demonstrates signed binary multiplication with rich, step-by-step visualization and AI-style explanations.

## Features
- Signed multiplication using Two's Complement and Booth's algorithm
- Detailed step visualization with minimal animations
- Mock AI explanation generator per step (no API keys required)
- React + Tailwind UI with clean panels and summary
- Simple Flask backend with JSON APIs

## Project Structure
```
/backend           # Flask server
  server.py       # Flask app with /api endpoints
  utils/          # Algorithms and explainer
  requirements.txt
  .env.example
/frontend          # React + Tailwind app (CRACO)
  src/
    App.js        # Main UI and integration
    index.js
    index.css
  package.json
  tailwind.config.js
  postcss.config.js
  .env.example
```

## Run Locally

### Backend
```bash
cd backend
cp .env.example .env
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python server.py
# Serves at http://127.0.0.1:5000
```

### Frontend
```bash
cd frontend
cp .env.example .env
YARN_ENABLE_IMMUTABLE_INSTALLS=false yarn install
yarn start
# Opens http://localhost:3000
```

## API
- POST `/api/multiply`
  - body: `{ num1, num2, algorithm: "standard"|"booths", bits }`
  - returns: steps, result_decimal, result_binary, metadata
- POST `/api/explain`
  - body: `{ operation_type: "step"|"multiply"|"algorithm", data: {...} }`
  - returns: `{ explanation }`

## Replacing Mock AI with Gemini (later)
- Add `GOOGLE_API_KEY` to backend `.env`
- In `backend/utils/ai_explainer.py`, replace `generate_explanation` with a Gemini call (see commented guidance inside the file)

## Notes
- Frontend expects backend at `http://127.0.0.1:5000` by default; override with `REACT_APP_API_BASE`.
- Input range is validated for the chosen bit-width.
