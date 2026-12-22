import os
import sys
import tempfile
import time
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from memebot import hostinfo  # noqa: E402


class TestHostInfo(unittest.TestCase):
    def test_reports_newest_file_and_finished_hours_only(self):
        d = tempfile.mkdtemp()
        cur = time.strftime("%Y-%m-%d/%H", time.gmtime())
        for h, n in (("2026-01-01/00", 100), ("2026-01-01/01", 300), (cur, 50)):
            os.makedirs(os.path.join(d, h))
            open(os.path.join(d, h, "trades.parquet"), "wb").write(b"x" * n)
        i = hostinfo.info(d)
        self.assertEqual(i["recent_hour_bytes"], [100, 300])        # the hour still being written is left out
        self.assertGreater(i["newest_file_ts"], time.time() - 60)
        self.assertGreater(i["disk_free_bytes"], 0)


if __name__ == "__main__":
    unittest.main()
