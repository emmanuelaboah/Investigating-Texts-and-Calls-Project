"""Run each course script in an isolated directory with synthetic records."""

import csv
import subprocess
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from Task3 import destination_code, summarize

ROOT = Path(__file__).resolve().parent
TEXTS = [("sender", "reader", "t0")]
CALLS = [
    ("(080)A", "(080)B", "t1", "30"),
    ("(080)A", "7012 sample", "t2", "10"),
    ("(080)A", "140sample", "t3", "20"),
    ("(011)C", "(080)B", "t4", "15"),
    ("sender", "(080)A", "t5", "5"),
]


class RecordTests(unittest.TestCase):
    def run_task(self, task):
        with TemporaryDirectory() as directory:
            for name, rows in (("texts.csv", TEXTS), ("calls.csv", CALLS)):
                with (Path(directory) / name).open(
                    "w", newline="", encoding="utf-8"
                ) as f:
                    csv.writer(f).writerows(rows)
            result = subprocess.run(
                [sys.executable, str(ROOT / f"Task{task}.py")],
                cwd=directory,
                capture_output=True,
                text=True,
                check=True,
                timeout=10,
            )
        return result.stdout.splitlines()

    def test_endpoints(self):
        first, last = self.run_task(0)
        self.assertIn("sender texts reader at time t0", first)
        self.assertIn("sender calls (080)A at time t5, lasting 5 seconds", last)

    def test_distinct_identifiers(self):
        self.assertEqual(
            self.run_task(1),
            ["There are 7 different telephone numbers in the records."],
        )

    def test_duration_includes_incoming_calls(self):
        self.assertIn("(080)A spent the longest time, 65 seconds", self.run_task(2)[0])

    def test_codes_and_local_share(self):
        _, *codes, percentage = self.run_task(3)
        self.assertEqual(codes, ["(080)", "140", "7012"])
        self.assertTrue(percentage.startswith("33.33 percent"))

    def test_only_outgoing(self):
        self.assertEqual(self.run_task(4)[1:], ["(011)C"])

    def test_no_local_origins(self):
        self.assertEqual(summarize(CALLS[-2:]), ([], None))

    def test_prefixes(self):
        self.assertEqual(destination_code("(0123)D"), "(0123)")
        self.assertEqual(destination_code("8012 sample"), "8012")
        self.assertIsNone(destination_code(""))


if __name__ == "__main__":
    unittest.main()
