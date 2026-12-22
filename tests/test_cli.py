import io
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path

from open_calculus_deck.cli import main

GOOD = "# Calculus I\n\n## Functions\n\n### Q: What is $f(2)$ if $f(x)=x^2$?\nA: $4$.\nTags: function\n"
BAD = "# D\n\n### Q: Broken?\n"


class CliTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.dir = Path(self.tmp.name)

    def _write(self, name, text):
        path = self.dir / name
        path.write_text(text, encoding="utf-8")
        return str(path)

    def test_convert_writes_tsv(self):
        src = self._write("good.md", GOOD)
        out = self.dir / "out.tsv"
        with redirect_stderr(io.StringIO()):
            rc = main(["convert", src, "-o", str(out)])
        self.assertEqual(rc, 0)
        tsv = out.read_text(encoding="utf-8")
        self.assertIn("#deck column:3", tsv)
        self.assertIn(r"\(f(2)\)", tsv)
        self.assertIn("Calculus I::Functions", tsv)

    def test_convert_refuses_invalid_source(self):
        src = self._write("bad.md", BAD)
        out = self.dir / "out.tsv"
        with redirect_stderr(io.StringIO()):
            rc = main(["convert", src, "-o", str(out)])
        self.assertEqual(rc, 1)
        self.assertFalse(out.exists())

    def test_validate_ok_and_stats(self):
        src = self._write("good.md", GOOD)
        stdout = io.StringIO()
        with redirect_stdout(stdout):
            self.assertEqual(main(["validate", src]), 0)
            self.assertEqual(main(["stats", src]), 0)
        text = stdout.getvalue()
        self.assertIn("validate: OK (1 card(s)", text)
        self.assertIn("Calculus I::Functions: 1", text)
        self.assertIn("function: 1", text)


if __name__ == "__main__":
    unittest.main()
