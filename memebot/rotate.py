"""
rotate.py -- keep every paper-state file under GitHub's 100 MB per-file limit.

Why (2026-12-22): funding.jsonl reached 100.01 MB on 2026-12-06. From then on GitHub rejected every save of the
paper-state branch, so each 5-hour bot run started again from the 2026-12-06 state and its trades were lost.

How: before each save, any top-level *.jsonl bigger than LIMIT is gzipped into archive/<name>/<name>-<UTC time>.jsonl.gz
and emptied. Nothing is deleted. read_all() reads the archives (oldest first) and then the live file, so the report
keeps counting every trade, top-up and circuit breaker since the start.

Usage: python -m memebot.rotate --state ../state
"""
import argparse
import glob
import gzip
import json
import os
import shutil
import time

LIMIT = 40 * 1024 * 1024          # rotate at 40 MB (gzip makes the archive ~5-10x smaller)
HARD = 95 * 1024 * 1024           # GitHub refuses files over 100 MB


def rotate(state, limit=LIMIT):
    done = []
    for path in sorted(glob.glob(os.path.join(state, "*.jsonl"))):
        if os.path.getsize(path) <= limit:
            continue
        stem = os.path.basename(path)[:-len(".jsonl")]
        os.makedirs(os.path.join(state, "archive", stem), exist_ok=True)
        dest = os.path.join(state, "archive", stem, f"{stem}-{time.strftime('%Y%m%dT%H%M%SZ', time.gmtime())}.jsonl.gz")
        with open(path, "rb") as src, gzip.open(dest, "wb", compresslevel=9) as out:
            shutil.copyfileobj(src, out)
        if os.path.getsize(dest) > HARD:
            os.remove(dest)
            raise RuntimeError(f"{path} still over {HARD} bytes after gzip; split it before saving")
        open(path, "w").close()
        done.append((path, dest))
    too_big = [p for p in glob.glob(os.path.join(state, "**", "*"), recursive=True)
               if os.path.isfile(p) and ".git" not in p.split(os.sep) and os.path.getsize(p) > HARD]
    return done, too_big


def read_all(state, name):
    """Every record of <name>.jsonl since the start: archives oldest first, then the live file."""
    stem = name[:-len(".jsonl")]
    for gz in sorted(glob.glob(os.path.join(state, "archive", stem, "*.jsonl.gz"))):
        with gzip.open(gz, "rt") as f:
            for line in f:
                if line.strip():
                    yield json.loads(line)
    path = os.path.join(state, name)
    if os.path.exists(path):
        with open(path) as f:
            for line in f:
                if line.strip():
                    yield json.loads(line)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--state", required=True)
    a = ap.parse_args()
    done, too_big = rotate(a.state)
    for src, dest in done:
        print(f"rotated {src} -> {dest}")
    if too_big:
        print("FILES OVER 95 MB (GitHub will refuse the save):", too_big)
        raise SystemExit(1)
