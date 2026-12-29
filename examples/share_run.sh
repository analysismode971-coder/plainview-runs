#!/bin/sh
# Share a run result and print the JSON reply (link in "url").
# Usage: ./share_run.sh "nightly e2e" passed      or      ./share_run.sh - - results.txt
# Keep NAME to plain words: it is inserted into JSON as is.
set -eu
BASE=https://plainview-agent.dev/_gh1-sh
NAME=${1:-"my run"}; STATUS=${2:-unknown}; FILE=${3:-}
if [ -n "$FILE" ]; then
  # A plain-text body is the private result: only its size and SHA-256 appear on the page.
  curl -fsS "$BASE/v1/runs" --data-binary "@$FILE"
else
  curl -fsS "$BASE/v1/runs" -H 'content-type: application/json' \
    -d "{\"name\":\"$NAME\",\"status\":\"$STATUS\"}"
fi
