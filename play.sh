#!/usr/bin/env bash
# Usage: ./play.sh [entertain|full]
cd "$(dirname "$0")" || exit 1
mode="${1:-entertain}"
CLAUDE_CODE_DISABLE_BACKGROUND_TASKS=1 claude -p "/start-game $mode" \
  --output-format stream-json --verbose \
  --allowedTools "Agent,Read,Edit,Write,Bash(date:*)" < /dev/null |
  python3 -u show.py "$mode"
