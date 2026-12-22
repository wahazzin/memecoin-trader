#!/usr/bin/env bash
# One-time setup of the memecoin paper bot + recorder on a Linux server (Ubuntu 24.04, e.g. Oracle Cloud Always Free).
# Why: GitHub disabled crypto-ai-trader for running 24/7 self-restarting Actions. Always-on processes live here;
# GitHub keeps the code, the small paper-state branch and the hourly health check.
# PAPER ONLY. No wallet, no private key, no signing code anywhere.
# Run as the default user (ubuntu):   curl -fsSL https://raw.githubusercontent.com/wahazzin/memecoin-trader/main/deploy/setup.sh | bash
set -euo pipefail
ROOT=/opt/memebot
sudo apt-get update -qq
sudo apt-get install -y -qq git python3 python3-venv python3-pip build-essential >/dev/null
sudo mkdir -p $ROOT && sudo chown "$USER" $ROOT
cd $ROOT
[ -d code ] || git clone -q https://github.com/wahazzin/memecoin-trader.git code
git -C code pull -q
python3 -m venv venv
./venv/bin/pip install -q --upgrade pip
./venv/bin/pip install -q -r code/requirements.txt
mkdir -p data

# Secrets: typed in by Yassin, hidden, stored only in /etc/memebot.env (readable by root and this user only).
if [ ! -f /etc/memebot.env ]; then
  echo "Paste each value and press Enter (nothing is shown while you type):"
  read -rsp "  GitHub token (fine-grained, memecoin-trader, Contents: read+write): " GH </dev/tty; echo
  read -rsp "  Discord webhook URL for the memecoin channel: " DW </dev/tty; echo
  read -rsp "  Helius API key (Enter to skip): " HK </dev/tty; echo
  printf 'GH_PUSH_TOKEN=%s\nDISCORD_WEBHOOK_URL=%s\nHELIUS_API_KEY=%s\n' "$GH" "$DW" "$HK" | sudo tee /etc/memebot.env >/dev/null
  sudo chown root:"$USER" /etc/memebot.env && sudo chmod 640 /etc/memebot.env
fi
set -a; . /etc/memebot.env; set +a

# paper-state branch (results), pushed every 5 min by memebot-save.timer
if [ ! -d state ]; then
  git clone -q --depth 1 --branch paper-state "https://x-access-token:${GH_PUSH_TOKEN}@github.com/wahazzin/memecoin-trader.git" state
fi
git -C state config user.name memebot && git -C state config user.email memebot@users.noreply.github.com

for u in memebot-recorder.service memebot-paperbot.service memebot-save.service memebot-save.timer memebot-update.service memebot-update.timer; do
  sed "s/__USER__/$USER/g" code/deploy/$u | sudo tee /etc/systemd/system/$u >/dev/null
done
sudo systemctl daemon-reload
sudo systemctl enable --now memebot-recorder.service memebot-paperbot.service memebot-save.timer memebot-update.timer
sleep 5
systemctl --no-pager --lines=0 status memebot-recorder memebot-paperbot | grep -E "Loaded|Active"
echo "Done. Recorder + paper bot are running and restart themselves after crashes or reboots."
