#!/usr/bin/env python3
"""test_check_render.py: regression tests for check-render.py.

No LaTeX build and no real PDF. Each test writes a section file and an
empty main.pdf into a temporary directory under scripts/tests/ (removed
afterwards) and replaces pdf_texts() with a word list built in the test.

Usage: python3 test_check_render.py [-v]
"""
import contextlib, importlib.util, io, os, pathlib, sys, tempfile, unittest
from unittest import mock

sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("check_render", HERE.parent / "check-render.py")
if spec is None or spec.loader is None:
    raise ImportError(f"cannot load {HERE.parent / 'check-render.py'}")
cr = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cr)

# one segment (no commands), so the last word ends the last run
SOURCE = ("The writer holds the lock while the reader scans the table "
          "and the scan would not be wait-free anymore.\n")
CAPTION = "figure 3 latency under load for each policy".split()

def pdf_words(drop_last=False):
    """The source words as the PDF would show them, with a float caption
    inside the run "would not be waitfree" (a 2+2 split), and optionally
    without the final word."""
    words = cr.norm_words(SOURCE)
    k = words.index("be")
    out = words[:k] + CAPTION + words[k:]
    if drop_last:
        out = out[:-1]
    return out + ["references"]

class CheckRender(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(dir=HERE)
        self.dir = pathlib.Path(self.tmp.name)
        (self.dir / "body.tex").write_text(SOURCE)
        pdf = self.dir / "main.pdf"
        pdf.write_bytes(b"")
        # the PDF is newer than the source unless a test says otherwise
        t = (self.dir / "body.tex").stat().st_mtime + 10
        os.utime(pdf, (t, t))

    def tearDown(self):
        self.tmp.cleanup()

    def run_main(self, words=None, args=None):
        """Run main() with mocked extraction; return (status, out, err)."""
        texts = None if words is None else [" " + " ".join(words) + " "] * 3
        out, err = io.StringIO(), io.StringIO()
        argv = ["check-render.py"] + (args or [str(self.dir), "body.tex"])
        with mock.patch.object(sys, "argv", argv), \
             contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            ctx = (mock.patch.object(cr, "pdf_texts", return_value=texts)
                   if texts is not None else contextlib.nullcontext())
            with ctx, self.assertRaises(SystemExit) as e:
                cr.main()
        return e.exception.code, out.getvalue(), err.getvalue()

    def test_bridge_without_loss_passes(self):
        status, out, _ = self.run_main(pdf_words())
        self.assertEqual(status, 0, out)
        self.assertIn("== 0 missing", out)

    def test_deleted_word_next_to_bridge_is_reported(self):
        status, out, _ = self.run_main(pdf_words(drop_last=True))
        self.assertEqual(status, 1, out)
        self.assertIn("not in PDF: 'not be waitfree anymore'", out)

    def test_missing_pdf_exits_2(self):
        (self.dir / "main.pdf").unlink()
        status, _, err = self.run_main(pdf_words())
        self.assertEqual(status, 2)
        self.assertIn("no PDF at", err)
        self.assertNotIn("Traceback", err)

    def test_missing_pdftotext_exits_2(self):
        with mock.patch.object(cr.shutil, "which", return_value=None):
            status, _, err = self.run_main()
        self.assertEqual(status, 2)
        self.assertIn("not found", err)

    def test_stale_pdf_warns(self):
        pdf = self.dir / "main.pdf"
        t = (self.dir / "body.tex").stat().st_mtime - 10
        os.utime(pdf, (t, t))
        status, _, err = self.run_main(pdf_words())
        self.assertEqual(status, 0)
        self.assertIn("is older than body.tex", err)

    def test_escaped_backslash_starts_comment(self):
        tex = "Kept words here \\\\% hidden comment words\n50\\% of runs stay\n"
        words = cr.norm_words(" ".join(cr.source_segments(tex)))
        self.assertNotIn("hidden", words)
        self.assertIn("50", words)
        self.assertIn("runs", words)

if __name__ == "__main__":
    unittest.main()
