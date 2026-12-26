import json
import subprocess
import sys
import unittest
from pathlib import Path
from main import transform


class Tests(unittest.TestCase):
    def test_example(self):
        self.assertEqual(transform('1 2 3 4 100'), {'count': 5, 'p50': 3, 'p95': 100, 'p99': 100})

    def test_boundary(self):
        self.assertEqual(transform('0'), {'count': 1, 'p50': 0, 'p95': 0, 'p99': 0})

    def test_pipe(self):
        run = subprocess.run([sys.executable, "main.py"], input='1 2 3 4 100',
                             text=True, capture_output=True, check=True)
        self.assertEqual(json.loads(run.stdout), {'count': 5, 'p50': 3, 'p95': 100, 'p99': 100})

    def test_file(self):
        output = subprocess.check_output([sys.executable, "main.py", "example.txt"])
        self.assertEqual(json.loads(output), {'count': 5, 'p50': 3, 'p95': 100, 'p99': 100})


if __name__ == "__main__":
    unittest.main()
