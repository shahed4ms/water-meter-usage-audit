import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def run(path):
    return subprocess.run(
        [sys.executable, str(ROOT / "audit.py"), str(path), "--limit", "200"],
        capture_output=True,
        text=True,
    )


class UsageTests(unittest.TestCase):
    def test_daily_deltas_and_threshold_boundary(self):
        result = run(ROOT / "demo.csv")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout.splitlines(), [
            "date,litres_used,status",
            "2026-12-02,120,ok",
            "2026-12-03,260,high",
            "2026-12-04,200,ok",
        ])

    def test_reset_rejects_report_before_printing(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "reset.csv"
            demo = (ROOT / "demo.csv").read_text(encoding="utf-8")
            path.write_text(demo + "2026-12-05,50\n", encoding="utf-8")
            result = run(path)
        self.assertEqual(result.returncode, 2)
        self.assertEqual(result.stdout, "")
        self.assertIn("row 6: meter reading decreased", result.stderr)
