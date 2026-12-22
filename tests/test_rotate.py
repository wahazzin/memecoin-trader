import gzip
import json
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from memebot import rotate, report  # noqa: E402


class TestRotate(unittest.TestCase):
    def test_big_log_is_archived_not_lost_and_report_still_sees_it(self):
        d = tempfile.mkdtemp()
        with open(os.path.join(d, "events.jsonl"), "w") as f:
            for i in range(3000):
                f.write(json.dumps({"ts": i, "type": "TOP_UP", "arm": "m1_pass", "added_sol": 1.0, "pad": "x" * 200}) + "\n")
        with open(os.path.join(d, "orders.jsonl"), "w") as f:
            f.write(json.dumps({"ts": 1}) + "\n")
        done, too_big = rotate.rotate(d, limit=100_000)
        self.assertEqual([os.path.basename(s) for s, _ in done], ["events.jsonl"])     # small file untouched
        self.assertEqual(os.path.getsize(os.path.join(d, "events.jsonl")), 0)
        self.assertFalse(too_big)
        with open(os.path.join(d, "events.jsonl"), "a") as f:
            f.write(json.dumps({"ts": 5000, "type": "TOP_UP", "arm": "m1_pass", "added_sol": 2.0}) + "\n")
        recs = list(rotate.read_all(d, "events.jsonl"))
        self.assertEqual(len(recs), 3001)
        self.assertEqual(recs[-1]["ts"], 5000)
        self.assertEqual(len(report.read(os.path.join(d, "events.jsonl"))), 3001)
        gz = done[0][1]
        with gzip.open(gz, "rt") as f:
            self.assertEqual(sum(1 for _ in f), 3000)


if __name__ == "__main__":
    unittest.main()
