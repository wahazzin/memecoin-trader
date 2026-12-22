#!/usr/bin/env bash
# Every 5 min (memebot-save.timer): weekly copy on Mondays, rotate big logs, rebuild REPORT.md, write a host
# heartbeat for the GitHub health check, then commit + push the paper-state branch. Same steps as the old workflow.
set -uo pipefail
ROOT=/opt/memebot; cd $ROOT/code
PY=$ROOT/venv/bin/python
wk=$(date -u +%G-W%V); mkdir -p ../state/weekly ../state/status
if [ "$(date -u +%u)" = "1" ] && [ ! -f "../state/weekly/$wk.md" ]; then
  $PY -m memebot.report --state ../state --days 7 >/dev/null 2>&1 && cp ../state/REPORT.md "../state/weekly/$wk.md" || true
fi
$PY -m memebot.rotate --state ../state || $PY -m memebot.notify "Memecoin paper bot: a state file is over 95 MB, saves will fail. Paper only."
$PY -m memebot.report --state ../state >/dev/null 2>&1 || true
$PY -m memebot.hostinfo --data $ROOT/data --out ../state/status/host.json || true
cd ../state && git add -A && { git diff --cached --quiet || { git commit -q -m "paper state $(date -u +%Y-%m-%dT%H:%MZ)" && git push -q origin HEAD:paper-state; }; } || echo "save failed, retry next round"
