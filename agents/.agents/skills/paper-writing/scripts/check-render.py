#!/usr/bin/env python3
"""check-render.py: verify that the .tex sources reach the PDF.

Strips LaTeX comments and markup from each section source, splits the
text into segments at commands, math, table cells and environments, and
checks that every run of N consecutive words in a segment appears in
the pdftotext output. A missing run means text was commented out,
swallowed by a macro, or lost in an edit. Build the PDF first.

Coverage is partial. Not checked: figure, table, tabular and
tikzpicture environments (captions included), fragments under N words,
and text the source itself comments out. Files come from lines in
main.tex that start with \\input{name} (indentation, digits, paths and a
.tex suffix allowed); the z-, macros, title, bib and todo files are
skipped by name. Conditional inputs on a line with other commands,
\\include, and inputs nested in other files are not followed. A reported
run is a suspected mismatch to inspect against the PDF, not proof of
loss. Text an edit newly commented out shows only in a diff against the
pre-edit source.

Exit status: 0 when every checked run was found, 1 when runs are
missing, 2 when a named file, main.pdf, pdfinfo or pdftotext is missing,
or no run was checked (the check was inconclusive). A main.pdf older
than any checked source draws a warning on stderr.

A "%" starts a comment unless an odd number of backslashes precedes it,
so "\\\\%" (an escaped backslash, then a comment) hides the rest of the
line.

A run that a column or page break splits 2+2, with float captions or
headings in between, is bridged and not reported. Its neighbours are
accepted only if their own side of the break is in the PDF: the first
N-1 words of the run before it, the last N-1 words of the run after it.
A word deleted next to a break therefore still shows. Runs that remain
reported are either real losses or breaks the bridge could not cover (a
hyphenated word split across a page, a figure's own text longer than
WINDOW words between the halves):
read each one against the PDF before dismissing it. A reported run of
the form "<last word before> the <first words of a sentence>" is the
signature of a sentence swallowed by a comment or a macro.

Usage: check-render.py [-v] [-n N] <doc-dir> [section.tex ...]
"""
import re, shutil, subprocess, sys, pathlib
from typing import NoReturn

WINDOW = 600   # words a column or page break may insert between the halves of a run (a table page can be long)

def norm_words(text, pdf=False):
    text = text.replace("\u00ad", "")
    if pdf:
        text = re.sub(r"-\s*\n\s*", "", text)        # words hyphenated at line or page ends
    text = re.sub(r"[\u2018\u2019\u201c\u201d`']", "", text)
    text = text.replace("\u03bc", "u").replace("\u00b5", "u")
    text = text.replace("-", "").replace("\u2013", "").replace("\u2014", "")
    return [w.lower() for w in re.findall(r"[A-Za-z0-9]+(?:\.[0-9]+)?", text)]

def strip_comment(line):
    """Drop a LaTeX comment: a % after an even number of backslashes
    (none, or escaped backslashes such as \\\\%). An escaped percent
    sign (\\%) stays."""
    return re.sub(r"(?<!\\)((?:\\\\)*)%.*$", r"\1", line)

def source_segments(tex):
    lines = []
    for line in tex.split("\n"):
        line = re.sub(r"^%.*$", "", line)
        line = strip_comment(line)
        lines.append(line)
    s = "\n".join(lines)
    s = re.sub(r"\\begin\{(tabular|table|figure|tikzpicture)\*?\}.*?\\end\{\1\*?\}", " ", s, flags=re.S)
    s = s.replace("~", " ").replace("\\,", " ").replace("\\ ", " ")
    s = s.replace("\\%", "%").replace("\\&", "&").replace("\\_", "_")
    s = re.sub(r"\\(emph|textbf|texttt|textit|mysub|hypoc)\b", "", s)
    s = re.sub(r"(\\ref\{[^}]*\})([a-z])\b", r"\1", s)   # subfigure letter after a \ref
    parts = re.split(r"\\[A-Za-z@]+\*?(?:\[[^\]]*\])?(?:\{[^{}]*\})*|\$[^$]*\$|\\\[.*?\\\]|[{}&]|\\\\", s, flags=re.S)
    return parts

def fail(msg) -> NoReturn:
    """Exit 2 (inconclusive) with a message instead of a traceback."""
    print(f"check-render: {msg}", file=sys.stderr)
    sys.exit(2)

def pdf_texts(pdf):
    """Return the normalized word text of three pdftotext extractions of
    pdf, each padded with a space on both sides."""
    for tool in ("pdfinfo", "pdftotext"):
        if shutil.which(tool) is None:
            fail(f"{tool} not found; install poppler (poppler-utils)")
    def run(cmd):
        try:
            return subprocess.run(cmd, capture_output=True, text=True, check=True).stdout
        except subprocess.CalledProcessError as e:
            fail(f"{cmd[0]} failed on {pdf} (status {e.returncode}): {e.stderr.strip()}")
    # pdftotext in default mode mostly follows the two columns, but pages
    # with floats can interleave; the left and right half-page extracts
    # cover those cases. A run passes if any extraction contains it.
    info = run(["pdfinfo", str(pdf)])
    m = re.search(r"Page size:\s+([\d.]+) x ([\d.]+)", info)
    w, h = (float(m.group(1)), float(m.group(2))) if m else (612.0, 792.0)
    def extract(*opts):
        t = run(["pdftotext", *opts, str(pdf), "-"])
        t = re.sub(r"^\s*\d+(\.\d+)*\s*$", "", t, flags=re.M)   # page and stray section numbers
        return " " + " ".join(norm_words(t, pdf=True)) + " "
    half = str(int(w / 2))
    return [extract(), extract("-x", "0", "-y", "0", "-W", half, "-H", str(int(h))),
            extract("-x", half, "-y", "0", "-W", half, "-H", str(int(h)))]

def bridged(words, pdf_lists):
    """True if the run is split 2+2 by a column or page break: its
    first two words end somewhere and its last two words start within
    the next WINDOW words of some extraction (float captions, headings
    and page furniture sit in between)."""
    head, tail = words[:2], words[2:]
    for lst in pdf_lists:
        for i in range(len(lst) - 1):
            if lst[i:i+2] == head:
                window = lst[i+2:i+2+WINDOW]
                for j in range(len(window) - len(tail) + 1):
                    if window[j:j+len(tail)] == tail:
                        return True
    return False

def main():
    args = sys.argv[1:]
    verbose = False; n = 4
    while args and args[0].startswith("-"):
        a = args.pop(0)
        if a == "-v": verbose = True
        elif a == "-n" and args: n = int(args.pop(0))
        else: fail(f"unknown option: {a}")
    if not args:
        fail("usage: check-render.py [-v] [-n N] <doc-dir> [section.tex ...]")
    docdir = pathlib.Path(args.pop(0))
    pdf = docdir / "main.pdf"
    if not pdf.exists():
        fail(f"no PDF at {pdf}; build it first")
    if args:
        files = [docdir / f for f in args]
    else:
        if not (docdir / "main.tex").exists():
            fail(f"no such file: {docdir / 'main.tex'}; name the section files instead")
        main_tex = (docdir / "main.tex").read_text()
        names = re.findall(r"^[ \t]*\\input\{([A-Za-z0-9_./-]+?)(?:\.tex)?\}", main_tex, flags=re.M)
        files = [docdir / f"{x}.tex" for x in names
                 if not re.match(r"^(z-|macros|title|bib|todo)", pathlib.Path(x).name)]
    absent = [f for f in files if not f.exists()]
    if absent:
        for f in absent:
            print(f"check-render: no such file: {f}", file=sys.stderr)
        sys.exit(2)
    # a PDF older than a source cannot show that source's latest edit
    stale = [f.name for f in files if f.stat().st_mtime > pdf.stat().st_mtime]
    if stale:
        print(f"check-render: warning: {pdf} is older than {', '.join(stale)}; "
              "rebuild it before trusting the result", file=sys.stderr)
    texts = pdf_texts(pdf)
    pdf_joined = "\n".join(texts)
    pdf_lists = [t.split() for t in texts]

    def in_pdf(words):
        return f" {' '.join(words)} " in pdf_joined

    missing = 0
    checked = 0
    for f in files:
        for seg in source_segments(f.read_text()):
            words = norm_words(seg)
            runs = [words[i:i+n] for i in range(0, max(0, len(words) - n + 1))]
            checked += len(runs)
            found = [in_pdf(r) for r in runs]
            # a break between two words leaves up to n-1 consecutive runs
            # unfound; the one split 2+2 bridges. Its neighbours pass only
            # if their own side of the break is in the PDF (the first n-1
            # words before it, the last n-1 words after it), so a word
            # deleted next to the break is still reported. A dropped word
            # or phrase elsewhere has no bridged run near it, because every
            # 2+2 split then has an absent half.
            br = [False if ok else bridged(r, pdf_lists) for r, ok in zip(runs, found)]
            for i, r in enumerate(runs):
                if found[i]:
                    continue
                before = i + 1 < len(runs) and br[i+1] and in_pdf(r[:n-1])
                after = i > 0 and br[i-1] and in_pdf(r[1:])
                if br[i] or before or after:
                    if verbose:
                        print(f"{f.name}: bridged across a break: '{' '.join(r)}'", file=sys.stderr)
                    continue
                print(f"{f.name}: not in PDF: '{' '.join(r)}'")
                missing += 1
        if verbose:
            print(f"[check-render] {f.name}: checked", file=sys.stderr)
    print(f"== {missing} missing run(s) of {n} words across {len(files)} file(s); {checked} run(s) checked")
    if checked == 0:
        print("== inconclusive: no run was checked", file=sys.stderr)
        sys.exit(2)
    sys.exit(1 if missing else 0)

if __name__ == "__main__":
    main()
