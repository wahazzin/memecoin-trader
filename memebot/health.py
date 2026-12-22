"""health.py -- are all bots alive? Uses only public GitHub data. Alerts to Discord when stale.
Alert state (last alert per problem) is kept in the `health-state` branch to avoid spamming."""
import json
import os
import subprocess
import time

import requests

from memebot import notify

API = "https://api.github.com"
H = {"Accept": "application/vnd.github+json"}
if os.environ.get("GH_TOKEN"):
    H["Authorization"] = f"Bearer {os.environ['GH_TOKEN']}"


def last_commit_age(repo, branch):
    js = requests.get(f"{API}/repos/{repo}/commits", headers=H, params={"sha": branch, "per_page": 1}, timeout=30).json()
    t = js[0]["commit"]["committer"]["date"]
    return time.time() - time.mktime(time.strptime(t, "%Y-%m-%dT%H:%M:%SZ")) + time.timezone * 0


def newest_release_asset_age(repo):
    rels = requests.get(f"{API}/repos/{repo}/releases", headers=H, params={"per_page": 2}, timeout=30).json()
    ts = [a["created_at"] for r in rels for a in r.get("assets", [])]
    if not ts:
        return 1e9
    t = max(ts)
    return time.time() - _utc(t)


def _utc(t):
    import calendar
    return calendar.timegm(time.strptime(t, "%Y-%m-%dT%H:%M:%SZ"))


def tail_text(url, nbytes, head=requests.head, get=requests.get):
    """Last ~nbytes of a raw.githubusercontent file. Since ~2026-11-06 raw.githubusercontent answers SUFFIX ranges
    ("bytes=-4000") with 501 "Unsupported client range" (false "couldn't read the bot's signals" alerts every 6 h).
    Explicit ranges ("bytes=START-") still work, so ask for the length first (HEAD, no gzip), then the tail."""
    h = {"Accept-Encoding": "identity"}       # no gzip: a byte range of a gzipped file cannot be decoded
    rh = head(url, headers=h, timeout=30, allow_redirects=True)
    rh.raise_for_status()
    size = int(rh.headers.get("Content-Length", 0) or 0)
    if size <= nbytes:
        r = get(url, headers=h, timeout=30)
    else:
        r = get(url, headers={**h, "Range": f"bytes={size - nbytes}-"}, timeout=30)
    r.raise_for_status()
    return r.text


def recent_asset_sizes(repo, n=51):
    rels = requests.get(f"{API}/repos/{repo}/releases", headers=H, params={"per_page": 4}, timeout=30).json()
    assets = sorted((a["created_at"], a["size"]) for r in rels for a in r.get("assets", []))
    return [sz for _, sz in assets[-n:]]


def small_uploads(sizes, k=3, frac=0.25):
    """sizes oldest->newest. Message if the k newest are all below frac x the median of the earlier ones."""
    if len(sizes) < k + 12:
        return None
    base = sorted(sizes[:-k])[len(sizes[:-k]) // 2]
    new = sizes[-k:]
    if base > 0 and all(x < frac * base for x in new):
        return (f"Memecoin recorder is uploading almost empty files: last {k} hours "
                f"{', '.join(f'{x / 1e6:.2f}' for x in new)} MB vs normal ~{base / 1e6:.1f} MB. "
                "A data feed (probably the new-coin feed) is down, so coins and trades aren't being recorded.")
    return None


def running(repo, wf):
    js = requests.get(f"{API}/repos/{repo}/actions/workflows/{wf}/runs", headers=H, params={"status": "in_progress"}, timeout=30).json()
    return js.get("total_count", 0)


def host_info():
    """status/host.json on paper-state, written by the server (memebot/hostinfo.py); None while bots run on Actions."""
    try:
        r = requests.get(f"{API}/repos/wahazzin/memecoin-trader/contents/status/host.json", headers={**H, "Accept":
                         "application/vnd.github.raw+json"}, params={"ref": "paper-state"}, timeout=30)
        return r.json() if r.status_code == 200 else None
    except Exception:
        return None


def checks():
    out = []
    try:
        js = requests.get(f"{API}/repos/wahazzin/memecoin-trader/commits", headers=H,
                          params={"sha": "paper-state", "per_page": 1}, timeout=30).json()
        age = time.time() - _utc(js[0]["commit"]["committer"]["date"])
        if age > 40 * 60:
            out.append(("paperbot", f"Memecoin paper bot hasn't saved for {age / 60:.0f} min (expected every 5 min)."))
    except Exception as e:
        out.append(("paperbot", f"Couldn't read the paper bot state ({type(e).__name__})."))
    host = host_info()
    if host is not None:
        # since 2026-12-23 the recorder runs on our own server and keeps its data there; it reports via host.json
        age = time.time() - host.get("newest_file_ts", 0)
        if age > 2.5 * 3600:
            out.append(("recorder", f"Memecoin recorder (server) hasn't written data for {age / 3600:.1f} h."))
        msg = small_uploads(host.get("recent_hour_bytes", []))
        if msg:
            out.append(("recorder_content", msg.replace("uploading almost empty files", "writing almost empty hours")))
        free, total = host.get("disk_free_bytes", 0), host.get("disk_total_bytes", 1)
        if free < 0.15 * total:
            out.append(("disk", f"Memecoin server disk is {100 - 100 * free / total:.0f}% full "
                                f"({free / 1e9:.0f} GB free). Recorder stops when it's full: ask Claude to compact old data."))
    else:                                   # bots still on GitHub Actions: recorder data in Releases
        try:
            age = newest_release_asset_age("wahazzin/memecoin-trader")
            if age > 2.5 * 3600:
                out.append(("recorder", f"Memecoin recorder hasn't uploaded data for {age / 3600:.1f} h (expected hourly)."))
        except Exception as e:
            out.append(("recorder", f"Couldn't read recorder uploads ({type(e).__name__})."))
        try:
            # content check (added 2026-11-23): on 2026-11-20 10:37-16:00 UTC PumpPortal (then the only source of new
            # coins) was down; the recorder kept uploading every hour, but the files held candles only, no new coins and
            # no trades. Upload-age alone can't see that. Alert when the 3 newest hourly files are all < 25% of the
            # median size of the 48 before them.
            msg = small_uploads(recent_asset_sizes("wahazzin/memecoin-trader"))
            if msg:
                out.append(("recorder_content", msg))
        except Exception as e:
            out.append(("recorder_content", f"Couldn't check recorder file sizes ({type(e).__name__})."))
    try:
        # 2026-12-22: funding.jsonl passed GitHub's 100 MB file limit and every save was refused for 16 days.
        # memebot/rotate.py now archives big logs; this check catches anything that still grows past 80 MB.
        tree = requests.get(f"{API}/repos/wahazzin/memecoin-trader/git/trees/paper-state", headers=H,
                            params={"recursive": 1}, timeout=30).json().get("tree", [])
        big = [(t["path"], t["size"]) for t in tree if t.get("type") == "blob" and t.get("size", 0) > 80e6]
        if big:
            out.append(("state_size", "Memecoin paper-state file(s) near GitHub's 100 MB limit: "
                                      + ", ".join(f"{p} {sz / 1e6:.0f} MB" for p, sz in big)
                                      + ". Saves fail above 100 MB. Paper only."))
    except Exception as e:
        out.append(("state_size", f"Couldn't check paper-state file sizes ({type(e).__name__})."))
    try:
        # silent-failure check: the bot judges ~5 coins/minute. If pump.fun changes its program and our decoder
        # stops understanding trades, everything keeps "running" but no coin is ever judged.
        url = "https://raw.githubusercontent.com/wahazzin/memecoin-trader/paper-state/signals.jsonl"
        text = tail_text(url, 20000)
        last = [l for l in text.splitlines() if l.startswith("{") and l.endswith("}")]
        ts = json.loads(last[-1])["ts"] if last else 0
        if time.time() - ts > 2 * 3600:
            out.append(("decoder", f"Memecoin bot hasn't judged a single coin in {(time.time() - ts) / 3600:.1f} h "
                                   "(normally ~5 per minute). pump.fun may have changed its program or the data feed broke."))
    except Exception as e:
        out.append(("decoder", f"Couldn't read the bot's signals ({type(e).__name__}: {str(e)[:120]})."))
    try:
        # early-warning tripwire on storage: the recorder adds ~250 MB/day of release files. GitHub has no
        # published total cap for releases, but very large repos can get flagged. Warn at 15 GB (~2 months),
        # well before it matters, with the projected date so there's time to compact old data.
        total, page, sizes = 0, 1, []
        while True:
            rels = requests.get(f"{API}/repos/wahazzin/memecoin-trader/releases", headers=H,
                                params={"per_page": 100, "page": page}, timeout=30).json()
            if not rels:
                break
            for r in rels:
                total += sum(a["size"] for a in r.get("assets", []))
            page += 1
        gb = total / 1e9
        if gb > 15:
            out.append(("storage", f"Memecoin recorder data is at {gb:.1f} GB (warning level 15 GB, ~250 MB/day). "
                                   "The M1/M2/W1 tests already ran on it (2026-11-23), so compacting is now due "
                                   "(storage plan in RESEARCH_LOG.md 2026-10-08): ask Claude to run it. Reminder repeats weekly."))
    except Exception as e:
        out.append(("storage", f"Couldn't measure recorder storage ({type(e).__name__})."))
    # the crypto AI trader has its own health check posting to its own channel (crypto-ai-trader/health.yml)
    return out


# How often an UNCHANGED problem is re-sent to Discord. Outages: every 6 h. Storage grows slowly and is not urgent
# (no money, no data at risk; compaction waits for M1/M2/W1): once a week. Added 2026-11-02 after the storage
# warning was re-sent every 6 h since 2026-10-27 (~17 identical pings).
REPEAT_S = {"storage": 7 * 86400}
DEFAULT_REPEAT_S = 6 * 3600


def alert_due(key, last, now):
    return now - last.get(key, 0) > REPEAT_S.get(key, DEFAULT_REPEAT_S)


def main():
    problems = checks()
    state_dir = "health_state"
    url = f"https://x-access-token:{os.environ.get('GH_TOKEN', '')}@github.com/wahazzin/memecoin-trader.git"
    have = subprocess.run(["git", "clone", "-q", "--depth", "1", "--branch", "health-state", url, state_dir]).returncode == 0
    if not have:
        os.makedirs(state_dir, exist_ok=True)
        subprocess.run(["git", "-C", state_dir, "init", "-q"]); subprocess.run(["git", "-C", state_dir, "checkout", "-q", "-b", "health-state"])
        subprocess.run(["git", "-C", state_dir, "remote", "add", "origin", url])
    p = os.path.join(state_dir, "alerts.json")
    last = json.load(open(p)) if os.path.exists(p) else {}
    now = time.time()
    sent = []
    for key, msg in problems:
        if alert_due(key, last, now):
            notify.send(f"⚠️ {msg} Paper only, no money at risk. I'll look into it when you next open the chat.")
            last[key] = now; sent.append(key)
    for key in list(last):
        if key not in [k for k, _ in problems] and last[key] > 0:
            notify.send(f"✅ Recovered: {key} is running again.")
            last[key] = 0
            sent.append(key)
    print("problems:", problems, "alerts sent:", sent)
    json.dump(last, open(p, "w"))
    subprocess.run(["git", "-C", state_dir, "-c", "user.name=memebot", "-c", "user.email=actions@github.com", "add", "-A"])
    subprocess.run(["git", "-C", state_dir, "-c", "user.name=memebot", "-c", "user.email=actions@github.com", "commit", "-q", "-m", "health"])
    subprocess.run(["git", "-C", state_dir, "push", "-q", "origin", "HEAD:health-state"])


if __name__ == "__main__":
    main()
