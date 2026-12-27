"""Verify that every standalone offline curriculum example runs."""
import subprocess
import sys
import unittest
from pathlib import Path


class CurriculumTests(unittest.TestCase):
    def test_all_offline_labs(self):
        labs = Path(__file__).parent / "lessons"
        for n in range(2, 31):
            with self.subTest(lesson=n):
                script = labs / f"lesson_{n:02d}.py"
                result = subprocess.run([sys.executable, str(script)],
                                        capture_output=True, text=True, timeout=10)
                self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
