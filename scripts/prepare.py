"""Prépare une leçon à partir de lectures/lectureNN/source/.

Usage : py -3.13 scripts/prepare.py 2
Les fichiers déjà présents dans work/ ne sont jamais écrasés.
"""
import json
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def run(*args):
    subprocess.run([str(a) for a in args], check=True)


def find(source, pattern, keyword=None):
    files = sorted(source.glob(pattern))
    if keyword:
        files = [f for f in files if keyword in f.name.lower()]
    if len(files) != 1:
        sys.exit(f"Attendu exactement un fichier {keyword or ''} {pattern} dans {source}, trouvé : "
                 f"{[f.name for f in files]}")
    return files[0]


def main(number):
    lec = ROOT / "lectures" / f"lecture{number:02d}"
    source, work = lec / "source", lec / "work"
    for d in (source, work, lec / "scenes", lec / "renders", lec / "final"):
        d.mkdir(parents=True, exist_ok=True)

    video = find(source, "*.mp4")
    transcript = find(source, "*.pdf", "transcript")
    boards = [p for p in source.iterdir()
              if p != transcript and p.suffix.lower() in (".pdf", ".png", ".jpg", ".jpeg")]
    if not boards:
        sys.exit(f"Aucune image de tableau (PDF, PNG ou JPG) dans {source}")

    audio = work / "audio.mp3"
    if not audio.exists():
        run("ffmpeg", "-v", "error", "-i", video, "-map", "0:a:0", "-q:a", "2", audio)

    text = work / "transcript.txt"
    if not text.exists():
        run("pdftotext", "-upw", "", "-layout", transcript, text)

    pages = work / "boards"
    if not pages.exists():
        pages.mkdir()
        for i, board in enumerate(sorted(boards), 1):
            if board.suffix.lower() == ".pdf":
                run("pdftoppm", "-upw", "", "-r", "150", "-png", board, pages / f"board{i}")
            else:
                shutil.copy2(board, pages / board.name)

    subtitles = work / "subtitles.srt"
    if not subtitles.exists():
        probe = subprocess.run(
            ["ffprobe", "-v", "error", "-select_streams", "s", "-show_entries", "stream=index",
             "-of", "csv=p=0", str(video)], capture_output=True, text=True, check=True)
        if probe.stdout.strip():
            run("ffmpeg", "-v", "error", "-i", video, "-map", "0:s:0", subtitles)
        else:
            print("ATTENTION : pas de piste de sous-titres dans la vidéo.")

    timestamps = work / "timestamps.json"
    if not timestamps.exists():
        from faster_whisper import WhisperModel

        segments, _ = WhisperModel("small", compute_type="int8").transcribe(
            str(audio), word_timestamps=True)
        data = [{"start": s.start, "end": s.end, "text": s.text,
                 "words": [{"start": w.start, "end": w.end, "word": w.word} for w in s.words]}
                for s in segments]
        timestamps.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")

    print(f"Prêt : {work}")


if __name__ == "__main__":
    main(int(sys.argv[1]))
