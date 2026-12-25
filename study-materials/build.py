"""Compile the study materials.

Usage (from anywhere):
    python study-materials/build.py              # every document
    python study-materials/build.py notes-ch1-2-sets workbook-units3-4

Each .tex is compiled twice with pdflatex; auxiliary files go to build/ (ignored by git),
the PDF is copied to pdf/. The report lists page count, overfull boxes and missing characters.
"""
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
BUILD = ROOT / "build"
PDF = ROOT / "pdf"


def compile_one(name: str) -> bool:
    tex = ROOT / f"{name}.tex"
    if not tex.exists():
        print(f"{name}: no such file")
        return False
    for _ in range(2):
        subprocess.run(
            ["pdflatex", "-interaction=nonstopmode", "-halt-on-error",
             f"-output-directory={BUILD}", tex.name],
            cwd=ROOT, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
        )
    log = (BUILD / f"{name}.log").read_text(encoding="latin-1")
    if re.search(r"^!", log, re.M):
        err = log[log.index("\n!") + 1:][:600]
        print(f"### {name}: ERROR\n{err}")
        return False
    pages = re.search(r"Output written on .*?\((\d+) page", log, re.S)
    overfull = log.count("Overfull")
    missing = log.count("Missing character")
    shutil.copy2(BUILD / f"{name}.pdf", PDF / f"{name}.pdf")
    print(f"{name}: {pages.group(1) if pages else '?'} pages; overfull: {overfull}; missing: {missing}")
    return True


def main() -> int:
    BUILD.mkdir(exist_ok=True)
    PDF.mkdir(exist_ok=True)
    names = sys.argv[1:] or sorted(p.stem for p in ROOT.glob("*.tex"))
    ok = all([compile_one(n) for n in names])
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
