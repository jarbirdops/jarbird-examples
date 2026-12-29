#!/usr/bin/env bash
set -euo pipefail

: "${JARBIRD_API_KEY:?Set JARBIRD_API_KEY first}"

curl -sS https://jarbird.com/api/v1/chat/completions \
  -H "Authorization: Bearer ${JARBIRD_API_KEY}" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "anthropic/claude-sonnet-5.6",
    "messages": [
      {"role": "user", "content": "Say hello in one sentence."}
    ]
  }'
echo
