# Running the recorder + paper bot on our own server (since 2026-12-23)

**Why:** GitHub disabled `crypto-ai-trader` (2026-11-26) for using Actions as an always-on server (self-restarting
24/7 workflows). GitHub's guidance: keep Actions for builds/tests/event jobs, run long-running bots elsewhere.
So the two always-on parts of this project run on a free Oracle Cloud "Always Free" Ubuntu VM.
GitHub keeps: the code, the small `paper-state` branch (results, pushed every 5 min) and the hourly health check.

PAPER ONLY. No wallet, no private key, no signing code. Secrets live only in `/etc/memebot.env` on the server
(mode 640) and in GitHub Secrets, never in the repo.

| Part | Where | How |
|---|---|---|
| Recorder (pump.fun market data) | server | `memebot-recorder.service`, data in `/opt/memebot/data` (stays on the server, no more Release uploads) |
| Paper bot | server | `memebot-paperbot.service`, state in `/opt/memebot/state` (= `paper-state` branch) |
| Save + report + heartbeat | server | `memebot-save.timer` every 5 min → `deploy/save_state.sh` → `status/host.json` |
| Code updates | server | `memebot-update.timer` every 30 min: `git pull`, restarts the bots only if main changed |
| Health check → Discord | GitHub Actions, hourly | reads `paper-state` + `status/host.json` (normal scheduled job) |

## Setup (once)
1. Create the VM (Ubuntu 24.04, ARM A1.Flex 2 OCPU / 12 GB, 100 GB disk).
2. Make a **fine-grained GitHub token**: only repo `memecoin-trader`, permission **Contents: Read and write**, 1 year.
3. SSH in (Oracle's **Cloud Shell** or `ssh -i key ubuntu@IP`) and run:
   `curl -fsSL https://raw.githubusercontent.com/wahazzin/memecoin-trader/main/deploy/setup.sh | bash`
   It asks for the token, the memecoin Discord webhook and the Helius key (typed hidden).
4. Check: `systemctl status memebot-recorder memebot-paperbot` → both `active (running)`.
5. Then (Claude does this): disable the old 24/7 workflows `recorder.yml` and `paperbot.yml` on GitHub.

## Every day use
- Logs: `journalctl -u memebot-paperbot -n 50` / `journalctl -u memebot-recorder -n 50`
- Restart: `sudo systemctl restart memebot-paperbot memebot-recorder`
- Disk: `df -h /opt/memebot` (health check alerts on Discord below 15 % free)
