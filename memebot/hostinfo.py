"""
hostinfo.py -- heartbeat of the server that runs the recorder + paper bot (since 2026-12-23, off GitHub Actions).
Written every 5 min to paper-state status/host.json so the GitHub health check can see the recorder without
release uploads: newest recorded file, size of each recent finished hour, total data size, free disk.
Usage: python -m memebot.hostinfo --data /opt/memebot/data --out ../state/status/host.json
"""
import argparse
import glob
import json
import os
import shutil
import time


def dir_size(path):
    return sum(os.path.getsize(f) for f in glob.glob(os.path.join(path, "**", "*"), recursive=True) if os.path.isfile(f))


def info(data):
    hours = sorted(h for h in glob.glob(os.path.join(data, "*", "*")) if os.path.isdir(h))
    files = [f for h in hours[-3:] for f in glob.glob(os.path.join(h, "**", "*"), recursive=True) if os.path.isfile(f)]
    newest = max((os.path.getmtime(f) for f in files), default=0)
    cur = time.strftime("%Y-%m-%d/%H", time.gmtime())
    done = [h for h in hours if not h.endswith(cur)]
    du = shutil.disk_usage(data)
    return {"ts": time.time(), "newest_file_ts": newest,
            "recent_hour_bytes": [dir_size(h) for h in done[-51:]],
            "disk_free_bytes": du.free, "disk_total_bytes": du.total}


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    os.makedirs(os.path.dirname(a.out), exist_ok=True)
    json.dump(info(a.data), open(a.out, "w"))
