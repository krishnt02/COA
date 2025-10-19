# Quick Start Guide

Get the AI-Powered Signed Multiplier Visualizer running in 2 minutes!

## Step 1: Install Backend Dependencies

```bash
cd backend
pip install -r requirements.txt
```

## Step 2: Install Frontend Dependencies

```bash
cd ../frontend
yarn install
```

## Step 3: Start Backend Server

```bash
cd ../backend
python3 server.py
```

Keep this terminal running. You should see:
```
* Running on http://127.0.0.1:5000
```

## Step 4: Start Frontend (New Terminal)

Open a **new terminal** and run:

```bash
cd frontend
yarn start
```

Your browser should automatically open to `http://localhost:3000`

## Step 5: Try It Out!

1. Enter two numbers (e.g., `7` and `-3`)
2. Click **"Multiply & Visualize"**
3. Watch the step-by-step visualization!

## Troubleshooting

**Backend doesn't start?**
- Try `python` instead of `python3`
- Make sure you're in the `backend/` directory

**Frontend doesn't start?**
- Delete `node_modules/` and run `yarn install` again
- Make sure you're in the `frontend/` directory

**Connection refused error?**
- Verify backend is running on port 5000
- Check that nothing else is using port 5000

---

For full documentation, see [README.md](README.md)
