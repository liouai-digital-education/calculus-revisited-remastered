# Calculus Revisited Remastered

New [Manim](https://www.manim.community/) animations for Prof. Herbert Gross's *Calculus Revisited:
Single Variable Calculus* (MIT OpenCourseWare, RES.18-006), synchronised with his original audio,
with study materials to go with each lecture.

*En français : animations Manim calées sur la voix originale d'Herbert Gross, avec documents d'étude.
Les contenus sont en anglais ; une partie de la documentation technique est en français.*

| Lecture | Topic | Video | Scenes | Storyboard | Study materials |
|---|---|---|---|---|---|
| 1 | Analytic Geometry | [YouTube](https://www.youtube.com/watch?v=bhed21AWafU) | [24 scenes](lectures/lecture01/scenes) | [PDF](portfolio/lecture01.pdf) | [Companion](study-materials/pdf/lesson01-companion.pdf), [cheat sheet](study-materials/pdf/lesson01-cheatsheet.pdf) |
| 2 | Functions | [YouTube](https://www.youtube.com/watch?v=n1voWh7KxxE) | [21 scenes](lectures/lecture02/scenes) | [PDF](portfolio/lecture02.pdf) | [Companion](study-materials/pdf/lesson02-companion.pdf), [cheat sheet](study-materials/pdf/lesson02-cheatsheet.pdf) |
| 3 | Inverse Functions | [YouTube](https://www.youtube.com/watch?v=L5H1UhIQG5Y) | [23 scenes](lectures/lecture03/scenes) | [PDF](portfolio/lecture03.pdf) | [Companion](study-materials/pdf/lesson03-companion.pdf), [cheat sheet](study-materials/pdf/lesson03-cheatsheet.pdf) |

**Studying on your own?** Start with the [self-study roadmap](study-materials/pdf/self-study-roadmap.pdf).

## What is in the repository

    lectures/lectureNN/
      scenes/          one Manim scene per segment
      work/            transcript, word timings, subtitles, segment list, teaching analysis
      final/           subtitles of the assembled video
    assets/            style guide and shared Manim module (charte.py)
    scripts/           prepare.py and assemble.py
    portfolio/         storyboards
    study-materials/   roadmap, pre-test, companions, cheat sheets, notes, workbooks (LaTeX and PDF)
    .claude/agents/    instructions of the two AI agents used in production
    CLAUDE.md          production workflow (in French)

Video and audio files are not included. The animated lectures are on YouTube (links above); the
original MIT files are on the
[course page](https://ocw.mit.edu/courses/res-18-006-calculus-revisited-single-variable-calculus-fall-2010/).

## Rebuilding a lecture

You need Python 3.13, FFmpeg, Poppler (`pdftotext`, `pdftoppm`) and a LaTeX distribution.
The project was developed on Windows.

    pip install -r requirements.txt

1. Put the lecture video (`.mp4`), the transcript (a PDF with "transcript" in its name) and the
   blackboard photos in `lectures/lecture01/source/`.
2. Extract the audio. Files already in `work/` are kept.

       python scripts/prepare.py 1

3. Render each scene, then copy the result to `lectures/lecture01/renders/segMM.mp4`.
   Classes are named `Lecture1SegMM` in lecture 1 and `LectureNNSegMM` from lecture 2 on (`Lecture02SegMM`).

       python -m manim -qh lectures/lecture01/scenes/seg01.py Lecture1Seg01

4. Assemble the clips, audio and subtitles.

       python scripts/assemble.py 1

The published videos also show a portrait of Prof. Gross, which is not distributed here. Without
`assets/portrait_gross.png`, the video is assembled without it.

To rebuild the study materials: `python study-materials/build.py`.

## Credits and licence

Lectures, audio, transcripts and blackboards: Prof. Herbert Gross, MIT OpenCourseWare.
Animations and adaptation: Cédric Bohnert, Liouaï Digital Education, with AI assistance (Claude Code).

- Course content: [CC BY-NC-SA 4.0](LICENSE-CONTENT.md). Non-commercial use only.
- Generic tools (`scripts/`, `assets/charte.py`, both `build.py` files): [MIT](LICENSE-CODE).

This is an independent adaptation. It is not affiliated with or endorsed by MIT or MIT OpenCourseWare.
