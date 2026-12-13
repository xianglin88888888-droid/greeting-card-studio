import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

root = Path(__file__).resolve().parent
cli = [sys.executable, root / "skills/greeting-card-studio/scripts/card.py"]


class Cards(unittest.TestCase):
    def test_examples(self):
        with tempfile.TemporaryDirectory() as folder:
            for theme in ("winter", "birthday", "thanks"):
                dest = Path(folder) / (theme + ".html")
                subprocess.run([*cli, theme, dest], check=True)
                self.assertEqual(dest.read_text("utf8"), (root / "examples" / dest.name).read_text("utf8"))

    def test_custom_card(self):
        with tempfile.TemporaryDirectory() as folder:
            dest = Path(folder) / "卡.html"
            subprocess.run([*cli, "thanks", dest, "--message", "你好 <b>&"], check=True)
            data = dest.read_text("utf8")
            self.assertIn("你好 &lt;b&gt;&amp;", data)
            self.assertNotEqual(subprocess.run([*cli, "winter", dest], capture_output=True).returncode, 0)
            self.assertEqual(data, dest.read_text("utf8"))


if __name__ == "__main__":
    unittest.main()
