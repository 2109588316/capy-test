import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "wordcount.py"


class WordCountTest(unittest.TestCase):
    def test_counts_lines_words_chars(self):
        sample = ROOT / "README.md"
        result = subprocess.run(
            [sys.executable, str(SCRIPT), str(sample)],
            capture_output=True,
            text=True,
            check=True,
        )
        text = sample.read_text(encoding="utf-8")
        expected = (
            f"{len(text.splitlines())} lines, "
            f"{len(text.split())} words, "
            f"{len(text)} chars"
        )
        self.assertEqual(result.stdout.strip(), expected)

    def test_missing_file_exits_nonzero(self):
        result = subprocess.run(
            [sys.executable, str(SCRIPT), str(ROOT / "does-not-exist.txt")],
            capture_output=True,
            text=True,
        )
        self.assertEqual(result.returncode, 1)
        self.assertIn("wordcount:", result.stderr)


if __name__ == "__main__":
    unittest.main()
