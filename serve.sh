#!/usr/bin/env bash
# HackBiz 2026 — serve the site locally (offline-safe) and open it in Chrome.
set -euo pipefail
DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)/site"
PORT="${PORT:-4173}"

if lsof -nP -iTCP:"$PORT" -sTCP:LISTEN >/dev/null 2>&1; then
  echo "port $PORT already in use — open http://localhost:$PORT/"
else
  cd "$DIR"
  (python3 -m http.server "$PORT" >/tmp/hackbiz-serve.log 2>&1 &)
  sleep 1
  echo "serving $DIR at http://localhost:$PORT/"
fi

if [ "${1:-}" = "--no-open" ]; then exit 0; fi
open "http://localhost:$PORT/" 2>/dev/null || true
