#!/usr/bin/env bash
set -e

# ── python version check ─────────────────────────────────────────────────────
PYTHON=$(which python3.12 || which python3.11 || which python3.10 || echo "")
if [ -z "$PYTHON" ]; then
  echo "✗ Python 3.10+ required. Install via: brew install python@3.12"
  exit 1
fi

# ── stop previous ports ─────────────────────────────────────────────────────
echo "→ Stopping any process on ports 8000 and 5173..."
lsof -ti :8000 | xargs kill -9 2>/dev/null || true
lsof -ti :5173 | xargs kill -9 2>/dev/null || true
sleep 1
echo "  Ports cleared."

# ── env ──────────────────────────────────────────────────────────────────────
[ ! -f .env ] && cp .env.example .env 2>/dev/null || true

# ── backend ──────────────────────────────────────────────────────────────────
echo "→ Installing backend dependencies..."
$PYTHON -m venv .venv
source .venv/bin/activate
pip install -q --upgrade pip
pip install -q -r backend/requirements.txt

# ── frontend ─────────────────────────────────────────────────────────────────
echo "→ Installing frontend dependencies..."
cd frontend && npm install --silent && cd ..

# ── start ────────────────────────────────────────────────────────────────────
echo "→ Starting backend on http://localhost:8000"
source .venv/bin/activate
uvicorn backend.app.main:app --reload --host 0.0.0.0 --port 8000 &
BACKEND_PID=$!

echo "→ Starting frontend on http://localhost:5173"
cd frontend && npm run dev &
FRONTEND_PID=$!

echo ""
echo "  Backend  → http://localhost:8000"
echo "  API docs → http://localhost:8000/docs"
echo "  Frontend → http://localhost:5173"
echo ""
echo "Press Ctrl+C to stop."

trap "kill $BACKEND_PID $FRONTEND_PID 2>/dev/null; exit 0" INT TERM
wait
