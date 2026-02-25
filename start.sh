#!/usr/bin/env bash
# start.sh — Launches both the FastAPI backend and React frontend.
# Usage: ./start.sh

set -e

DIR="$(cd "$(dirname "$0")" && pwd)"

cleanup() {
  echo ""
  echo "Shutting down..."
  kill $BACKEND_PID $FRONTEND_PID 2>/dev/null
  wait $BACKEND_PID $FRONTEND_PID 2>/dev/null
  echo "Done."
}

trap cleanup EXIT INT TERM

# ── Backend ──────────────────────────────────────────────────────────────
echo "Starting backend on http://localhost:8000 ..."
source "$DIR/venv/bin/activate"
uvicorn api:app --reload --port 8000 --app-dir "$DIR" &
BACKEND_PID=$!

# ── Frontend ─────────────────────────────────────────────────────────────
echo "Starting frontend on http://localhost:5173 ..."
npm run dev --prefix "$DIR/frontend" &
FRONTEND_PID=$!

echo ""
echo "  Backend  → http://localhost:8000"
echo "  Frontend → http://localhost:5173"
echo ""
echo "Press Ctrl+C to stop both."

wait
