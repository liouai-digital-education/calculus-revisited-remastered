"""Construit le dossier de portfolio d'une leçon (PDF, storyboard compris).

Usage : py -3.13 portfolio/build.py 2 [--frames]
  --frames : réextrait les images du storyboard même si elles existent déjà.

Entrées  : lectures/lectureNN/work/segments.json, renders/segMM.mp4, work/boards/*
           portfolio/lectureNN/lectureNN.tex (contenu rédigé), portfolio/portfolio.sty
Sorties  : portfolio/lectureNN/images/ (images extraites), portfolio/lectureNN/generated.tex,
           portfolio/lectureNN.pdf
Outils   : ffmpeg, xelatex (TeX Live), numpy, Pillow.
"""
import argparse
import json
import os
import shutil
import subprocess
from pathlib import Path

import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
PORT = ROOT / "portfolio"
W, H, FPS = 160, 90, 2          # analyse basse résolution pour choisir les images
WINDOWS = [(0.12, 0.45), (0.45, 0.80), (0.80, 1.0)]


def mmss(s):
    s = int(round(s))
    return f"{s // 60:02d}:{s % 60:02d}"


def low_res_frames(video):
    raw = subprocess.run(
        ["ffmpeg", "-v", "error", "-i", str(video), "-vf",
         f"fps={FPS},scale={W}:{H},format=gray", "-f", "rawvideo", "-"],
        check=True, capture_output=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, H, W).astype(np.float32)


def pick_times(video):
    """Trois instants « posés » (peu de mouvement, beaucoup de contenu) par séquence."""
    f = low_res_frames(video)
    n = len(f)
    # Instabilité : part des pixels qui changent dans la seconde qui précède et qui suit.
    # Une écriture en cours (Write) change peu de pixels, mais jamais zéro.
    unstable = np.ones(n)
    for i in range(n):
        js = [j for j in range(i - 2, i + 3) if 0 <= j < n and j != i]
        unstable[i] = max((np.abs(f[j] - f[i]) > 25).mean() for j in js)
    ink = (f > 40).mean(axis=(1, 2))
    picks = []
    for a, b in WINDOWS:
        lo, hi = int(a * (n - 1)), max(int(b * (n - 1)), int(a * (n - 1)) + 1)
        idx = np.arange(lo, min(hi, n - 1))
        best = None
        # Seuil de stabilité de plus en plus tolérant tant que l'image retenue est trop vide
        # par rapport au contenu maximal de la fenêtre.
        for thr in (0.0005, 0.002, 0.006, 1.0):
            calm = idx[unstable[idx] < thr]
            if len(calm):
                best = int(calm[np.argmax(ink[calm])])
                if ink[best] >= 0.6 * ink[idx].max():
                    break
        picks.append(best / FPS)
    return picks


def extract(video, t, out):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{t:.2f}", "-i", str(video),
                    "-frames:v", "1", "-vf", "scale=1280:-1", "-q:v", "3", str(out)], check=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("lecture", type=int)
    ap.add_argument("--frames", action="store_true")
    args = ap.parse_args()
    nn = f"{args.lecture:02d}"
    lec = ROOT / "lectures" / f"lecture{nn}"
    out = PORT / f"lecture{nn}"
    img = out / "images"
    (img / "boards").mkdir(parents=True, exist_ok=True)

    cfg = json.loads((lec / "work" / "segments.json").read_text(encoding="utf-8"))
    segs = cfg["segments"]
    t0 = segs[0]["start"]
    lines = ["% Généré par portfolio/build.py — ne pas modifier.",
             f"\\def\\nbseg{{{len(segs)}}}",
             f"\\def\\dureetotale{{{mmss(cfg['end'] - t0)}}}"]
    for i, s in enumerate(segs):
        mm = f"{s['id']:02d}"
        end = segs[i + 1]["start"] if i + 1 < len(segs) else cfg["end"]
        video = lec / "renders" / f"seg{mm}.mp4"
        targets = [img / f"seg{mm}-{k}.jpg" for k in (1, 2, 3)]
        if args.frames or not all(p.exists() for p in targets):
            for t, p in zip(pick_times(video), targets):
                extract(video, t, p)
        lines.append(f"\\expandafter\\def\\csname segdeb{mm}\\endcsname{{{mmss(s['start'] - t0)}}}")
        lines.append(f"\\expandafter\\def\\csname segfin{mm}\\endcsname{{{mmss(end - t0)}}}")
    print(f"{len(segs)} séquences : images prêtes")

    # Tableaux originaux, réduits en JPEG (les chemins du projet contiennent « ### »).
    for b in sorted((lec / "work" / "boards").glob("*.png")):
        im = Image.open(b).convert("RGB")
        # Recadre sur les photos (pixels sombres) : les planches scannées ont de grandes marges.
        dark = np.asarray(im.convert("L")) < 110
        rows, cols = np.where(dark.sum(1) > dark.shape[1] * 0.05)[0], np.where(dark.sum(0) > dark.shape[0] * 0.05)[0]
        if len(rows) and len(cols):
            m = 12
            im = im.crop((max(cols[0] - m, 0), max(rows[0] - m, 0),
                          min(cols[-1] + m, im.width), min(rows[-1] + m, im.height)))
        im.thumbnail((2000, 2000))
        im.save(img / "boards" / (b.stem + ".jpg"), quality=88)
    (out / "generated.tex").write_text("\n".join(lines) + "\n", encoding="utf-8")

    build = out / "build"
    build.mkdir(exist_ok=True)
    env = {**os.environ, "TEXINPUTS": f".;..;{os.environ.get('TEXINPUTS', '')}"}
    for _ in range(2):
        r = subprocess.run(["xelatex", "-interaction=nonstopmode", "-halt-on-error",
                            "-output-directory=build", f"lecture{nn}.tex"],
                           cwd=out, capture_output=True, text=True, encoding="utf-8",
                           errors="replace", env=env)
        if r.returncode:
            print(r.stdout[-3000:])
            raise SystemExit("xelatex a échoué")
    shutil.copy(build / f"lecture{nn}.pdf", PORT / f"lecture{nn}.pdf")
    print(PORT / f"lecture{nn}.pdf")


if __name__ == "__main__":
    main()
