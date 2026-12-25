"""Assemble une leçon : clips calés sur leurs horodatages, audio original, portrait, sous-titres.

Usage : python scripts/assemble.py 2 [--out chemin.mp4]
Entrées : work/segments.json, work/audio.mp3, work/subtitles.srt, renders/segNN.mp4
segments.json : {"end": s, "segments": [{"id": 1, "start": s, "subtitles": "right" (optionnel)}]}
"""
import argparse
import json
import re
import shutil
import subprocess
import tempfile
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FPS = 60

ASS_HEADER = """[Script Info]
ScriptType: v4.00+
PlayResX: 1920
PlayResY: 1080
WrapStyle: 0

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, OutlineColour, BackColour, Bold, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV
Style: center,Arial,42,&H00FFFFFF,&H60000000,&H60000000,0,3,6,0,2,220,220,22
Style: right,Arial,42,&H00FFFFFF,&H60000000,&H60000000,0,3,6,0,3,760,40,22

[Events]
Format: Layer, Start, End, Style, Text
"""


def ffmpeg(*args, cwd=None):
    subprocess.run(["ffmpeg", "-v", "error", "-y", *map(str, args)], check=True, cwd=cwd)


def duration(path):
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(path)],
        capture_output=True, text=True, check=True)
    return float(out.stdout)


def seconds(stamp):
    h, m, s = stamp.strip().replace(",", ".").split(":")
    return int(h) * 3600 + int(m) * 60 + float(s)


def stamp(t, sep):
    ms = round(t * 1000)
    return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d}{sep}{ms % 1000:03d}"


def shifted_subtitles(path, segments, start, end):
    srt, events = [], []
    for block in re.split(r"\n\s*\n", path.read_text(encoding="utf-8-sig").strip()):
        lines = block.splitlines()
        a, b = (seconds(x) for x in lines[1].split("-->"))
        if b <= start or a >= end:
            continue
        a, b = max(a, start), min(b, end)
        text = re.sub(r"\s+", " ", re.sub(r"<[^>]+>|\{[^}]*\}", "", " ".join(lines[2:]))).strip()
        segment = [s for s in segments if s["start"] <= max(a, segments[0]["start"])][-1]
        style = segment.get("subtitles", "center")
        srt.append(f"{len(srt) + 1}\n{stamp(a - start, ',')} --> {stamp(b - start, ',')}\n{text}\n")
        events.append(f"Dialogue: 0,{stamp(a - start, '.')[1:-1]},{stamp(b - start, '.')[1:-1]},{style},{text}")
    return "\n".join(srt), ASS_HEADER + "\n".join(events) + "\n"


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("number", type=int)
    parser.add_argument("--out", type=Path)
    args = parser.parse_args()

    name = f"lecture{args.number:02d}"
    lec = ROOT / "lectures" / name
    plan = json.loads((lec / "work" / "segments.json").read_text(encoding="utf-8"))
    segments, end = plan["segments"], plan["end"]
    start = segments[0]["start"]
    renders = [lec / "renders" / f"seg{s['id']:02d}.mp4" for s in segments]
    missing = [r.name for r in renders if not r.exists()]
    if missing:
        raise SystemExit(f"Clips manquants : {missing}")

    out = (args.out or lec / "final" / f"{name}.mp4").resolve()
    subtitles = lec / "work" / "subtitles.srt"

    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        ends = [s["start"] for s in segments[1:]] + [end]
        parts = []
        for segment, render, stop in zip(segments, renders, ends):
            gap = stop - segment["start"] - duration(render)
            if abs(gap) > 1.5:
                print(f"ATTENTION seg{segment['id']:02d} : écart de {gap:+.2f}s avec son créneau")
            frames = round((stop - start) * FPS) - round((segment["start"] - start) * FPS)
            part = tmp / f"part{segment['id']:02d}.mp4"
            ffmpeg("-i", render, "-an", "-vf",
                   f"fps={FPS},scale=1920:1080,tpad=stop_mode=clone:stop_duration={max(gap, 0) + 5:.2f},format=yuv420p",
                   "-frames:v", frames, "-c:v", "libx264", "-crf", "16", "-video_track_timescale", "15360", part)
            parts.append(part)
        (tmp / "list.txt").write_text("".join(f"file '{p.as_posix()}'\n" for p in parts), encoding="utf-8")

        # Le portrait n'est pas distribué avec le dépôt : sans lui, la vidéo est assemblée sans incrustation.
        portrait = ROOT / "assets" / "portrait_gross.png"
        inputs, filters, audio_index = ["-i", "list.txt"], [], 1
        if portrait.exists():
            shutil.copy(portrait, tmp / "portrait.png")
            inputs += ["-i", "portrait.png"]
            filters.append("overlay=20:H-h-20")
            audio_index = 2
        else:
            print(f"Portrait absent ({portrait.name}) : assemblage sans portrait")
        srt = None
        if subtitles.exists():
            srt, ass = shifted_subtitles(subtitles, segments, start, end)
            (tmp / "subs.ass").write_text(ass, encoding="utf-8")
            filters.append("ass=subs.ass")
        # cwd=tmp évite l'échappement des chemins Windows dans le filtre ass
        chain = ("[0:v][1:v]" if portrait.exists() else "[0:v]") + ",".join(filters + ["format=yuv420p"]) + "[v]"
        ffmpeg("-f", "concat", "-safe", "0", *inputs,
               "-ss", start, "-t", f"{end - start:.2f}", "-i", (lec / "work" / "audio.mp3").resolve(),
               "-filter_complex", chain, "-map", "[v]", "-map", f"{audio_index}:a",
               "-c:v", "libx264", "-crf", "18", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
               "-movflags", "+faststart", "out.mp4", cwd=tmp)

        out.parent.mkdir(parents=True, exist_ok=True)
        if out.exists():
            backup = ROOT / "_archive" / name / f"{out.stem}_{time.strftime('%Y%m%d-%H%M%S')}.mp4"
            backup.parent.mkdir(parents=True, exist_ok=True)
            shutil.move(out, backup)
        shutil.copy(tmp / "out.mp4", out)
        if srt:
            out.with_suffix(".srt").write_text(srt, encoding="utf-8")
    print(f"{out} : {duration(out):.2f}s (attendu {end - start:.2f}s)")


if __name__ == "__main__":
    main()
