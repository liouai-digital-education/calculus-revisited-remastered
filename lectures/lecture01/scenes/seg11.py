"""
Sequence 11 -- "Critical counter-example: fourth power" (counter-example,
central pedagogical point).
Source: lecture1_audio.mp3, interval [698.49s, 763.19s] (target duration
64.70s; actual cut duration 64.73s, see manim/seg11_audio_cut.mp3).
Timestamps: faster-whisper word-level timestamps,
lecture1_whisper_timestamps.json (same file as sequences 1-10).

Start bound (698.49s) = start of the word "Now" opening "Now, the key step
is this.", the exact end bound of sequence 10 (see lecture1_seg10.py).

End bound (763.19s) = start of the word "And" opening "And by the way, as a
rather interesting aside, notice the geometric influence on how we read
this." -- the transitional sentence that opens sequence 12 (Sec 36, the
oral-only linguistic aside on why we say "cubed"/"squared" but not "to the
fourth" with a geometric name). Everything strictly before that word belongs
to sequence 11 (Sec 34-35): the (a+b)^4 counter-example.

Board content reused (lecture1_photos.pdf, Board 2, verified by direct
inspection of the rasterized photo, manim/board_photo-1.png):
  (a+b)^4 =
  a^4 + 4a^3b + 6a^2b^2
       + 4ab^3 + b^4
(written on 3 lines on the actual board, reproduced here on a single line
for legibility: "(a+b)^4 = a^4+4a^3b+6a^2b^2+4ab^3+b^4"). CONFIRMED: unlike
the (a+b)^2 panel (2x2 grid of areas) directly above it on the same board,
this panel carries NO diagram whatsoever -- only the algebraic text. This
is the entire pedagogical point of the segment: a fourth power cannot be
pictured in 3-dimensional space, yet the algebra is written and used just
the same.

Because no diagram exists for (a+b)^4 (four dimensions cannot be drawn),
this scene does NOT fabricate one. Instead, following the professor's own
words ("if we were to now give in to our geometric intuition ... the
counter example is ... in the fourth power case, we didn't have a
picture"), the segment opens with an ORIGINAL ILLUSTRATIVE SKETCH of a
*failed/impossible attempt* at a geometric picture (a tangled, self-
crossing sketch, explicitly marked with a red cross and a question mark),
which is abandoned before the algebra is written. This dramatizes -- without
asserting any actual 4D geometry -- exactly the sentence being spoken at
that moment. Two small recap icons (a green square for (a+b)^2 and a green
wireframe cube for (a+b)^3, both checked) versus a small red crossed-out box
for (a+b)^4 are used later (Sec "we had a picture" / "we didn't have a
picture") as an ORIGINAL, purely symbolic recap -- not new geometric
content, just check/cross marks over minimal placeholder icons, to make the
spoken contrast visible. No 4-dimensional shape is ever depicted as if it
existed; the crossed box explicitly denotes its absence.

Timing correspondence table (t_local = t_absolute - 698.49):

start_abs | end_abs | local_start | local_end | spoken cue (verbatim whisper) | visual action
698.49 | 700.15 | 0.00  | 1.66  | "Now, the key step is this."                                              | blank board, wait (nothing written yet, matches board photo)
700.69 | 704.33 | 2.20  | 5.84  | "If we were to now give in to our geometric intuition and"               | Create tangled/self-crossing scribble (ILLUSTRATIVE "attempt" at a picture), label "?"
704.33 | 707.67 | 5.84  | 9.18  | "say, look it, why worry about algebra when it's so much"                | scribble grows more tangled (Create additional crossing lines)
707.67 | 710.75 | 9.18  | 12.26 | "easier to do this thing by geometry, the counter example"                | big red cross (X) drawn over the tangled attempt -- "impossible"
710.75 | 713.61 | 12.26 | 15.12 | "is, consider a plus b to the fourth power."                              | FadeOut crossed attempt; Write title "(a+b)^4" (board)
714.45 | 717.73 | 15.96 | 19.24 | "Now, by the binomial theorem, and I might add, the same"                 | Write small label "(binomial theorem)" under title
717.73 | 721.11 | 19.24 | 22.62 | "binomial theorem that allowed us to get these results, we"               | Indicate label (hold/emphasize)
721.11 | 722.47 | 22.62 | 23.98 | "can also write that this is what?"                                       | Write "=" after title
722.95 | 728.81 | 24.46 | 30.32 | "It's a to the fourth plus 4a cubed b plus 6a squared b"                  | Write "a^4+4a^3b+6a^2b^2" (board, line 2)
728.81 | 734.47 | 30.32 | 35.98 | "squared plus 4a b cubed plus b to the fourth."                           | Write "+4ab^3+b^4" (board, line 3), completing the expansion
734.97 | 737.33 | 36.48 | 38.84 | "Now, it's not important how we get this result."                        | Indicate full formula (de-emphasize derivation)
737.67 | 740.63 | 39.18 | 42.14 | "The important point is that analytically we can raise a"                | formula turns highlight color (analytic validity)
740.63 | 743.89 | 42.14 | 45.40 | "number to the fourth power just as easily as we can to the"             | hold highlighted formula
743.89 | 745.31 | 45.40 | 46.82 | "third power or the second power."                                       | FadeIn small recap labels "(a+b)^2" and "(a+b)^3" (side panel)
746.05 | 750.59 | 47.56 | 52.10 | "The only difference is that in the case of the third power,"            | FadeIn green square icon next to "(a+b)^2" label
750.93 | 752.31 | 52.44 | 53.82 | "we had a picture that we could use."                                     | FadeIn green wireframe-cube icon + checkmarks next to both labels
752.83 | 756.45 | 54.34 | 57.96 | "In the fourth power case, we didn't have a picture."                    | FadeIn red crossed-out box icon next to "(a+b)^4" title
756.45 | 759.87 | 57.96 | 61.38 | "And what a tragedy it would have been to say, hey, we can"              | Indicate/shake the crossed-out box icon
759.87 | 762.65 | 61.38 | 64.16 | "solve this problem because we can't draw the picture."                  | Indicate the formula in green (still valid) contrasted with the crossed box
762.65 | 763.19 | 64.16 | 64.70 | (trailing silence before "And by the way..." opens sequence 12, not treated here) | wait -> end of scene

REVISION (user request, supersedes the layout rows above): the expansion is
written on one centred line, result to the right of "="; it is erased at 40.0 s;
then a centred column (a+b)^4 (42.14), (a+b)^3 and (a+b)^2 (45.40), with a cube
(47.56), a square (52.44) and a red cross (54.34), ordered 2, 3, 4 top down.

No content beyond these words/board elements is added: the linguistic aside
on "cubed"/"squared" vocabulary (Sec 36, sequence 12) is not treated here.
"""

from manim import *
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "assets"))
from charte import *
import numpy as np


class Lecture1Seg11(Scene):
    def construct(self):
        # ------------------------------------------------------------
        # 0.00 -> 1.66s (=698.49 -> 700.15):
        # "Now, the key step is this."
        # Nothing written yet -- matches the board, which carries no
        # content until the counter-example is announced.
        # ------------------------------------------------------------
        self.wait(1.66)

        # ==============================================================
        # ORIGINAL ILLUSTRATIVE SKETCH: a failed/impossible attempt at a
        # geometric picture, dramatizing "if we were to give in to our
        # geometric intuition". This is explicitly a tangled, self-
        # crossing scribble -- not a claim about actual 4D geometry.
        # ==============================================================
        center = np.array([0.0, 0.0, 0.0])

        # First tangle: a handful of crossing line segments forming a
        # confused, unresolved "attempt" shape.
        np.random.seed(11)
        angles1 = np.linspace(0, 2 * np.pi, 7)[:-1]
        pts1 = [center + 1.3 * np.array([np.cos(a), np.sin(a) * 0.8, 0]) for a in angles1]
        tangle1 = VGroup(*[
            Line(pts1[i], pts1[(i + 3) % len(pts1)], color=MUTED, stroke_width=2)
            for i in range(len(pts1))
        ])
        q_mark = body("?", color=MUTED, size=F_TITLE).move_to(center + UP * 1.6)

        # ------------------------------------------------------------
        # 1.66 -> 5.84s (=700.69 -> 704.33):
        # "If we were to now give in to our geometric intuition and"
        # ------------------------------------------------------------
        self.play(
            LaggedStart(*[Create(line) for line in tangle1], lag_ratio=0.2),
            FadeIn(q_mark),
            run_time=5.84 - 1.66,
        )

        # ------------------------------------------------------------
        # 5.84 -> 9.18s (=704.33 -> 707.67):
        # "say, look it, why worry about algebra when it's so much"
        # ------------------------------------------------------------
        angles2 = np.linspace(0, 2 * np.pi, 5)[:-1] + 0.3
        pts2 = [center + 0.85 * np.array([np.cos(a), np.sin(a) * 0.9, 0]) for a in angles2]
        tangle2 = VGroup(*[
            Line(pts2[i], pts2[(i + 2) % len(pts2)], color=MUTED, stroke_width=2)
            for i in range(len(pts2))
        ])
        self.play(
            LaggedStart(*[Create(line) for line in tangle2], lag_ratio=0.25),
            run_time=9.18 - 5.84,
        )

        attempt = VGroup(tangle1, tangle2, q_mark)

        # ------------------------------------------------------------
        # 9.18 -> 12.26s (=707.67 -> 710.75):
        # "easier to do this thing by geometry, the counter example"
        # A big red cross marks the attempt as impossible.
        # ------------------------------------------------------------
        cross = VGroup(
            Line(center + 1.6 * UL, center + 1.6 * DR, color=WRONG, stroke_width=8),
            Line(center + 1.6 * UR, center + 1.6 * DL, color=WRONG, stroke_width=8),
        )
        self.play(Create(cross), run_time=12.26 - 9.18)

        # 12.26 -> 15.12: "is, consider a plus b to the fourth power."
        line = formula("(a+b)^4", "=", "a^4+4a^3b+6a^2b^2", "+4ab^3+b^4", size=F_MAIN)
        self.play(FadeOut(VGroup(attempt, cross), scale=0.7), run_time=0.6)
        self.play(Write(line[0]), run_time=15.12 - 12.26 - 0.6)
        self.wait(15.96 - 15.12)

        # 15.96 -> 22.62: "by the binomial theorem..."
        bt_label = body("(binomial theorem)", color=MUTED)
        bt_label.next_to(line, UP, buff=0.7)
        self.play(Write(bt_label), run_time=19.24 - 15.96)
        self.play(Indicate(bt_label, scale_factor=1.1, color=BUILD), run_time=22.62 - 19.24)

        # 22.62 -> 23.98: "can also write that this is what?"
        self.play(Write(line[1]), run_time=23.98 - 22.62)
        self.wait(24.46 - 23.98)

        # 24.46 -> 35.98: the expansion, to the right of "=".
        self.play(Write(line[2]), run_time=30.32 - 24.46)
        self.play(Write(line[3]), run_time=35.98 - 30.32)
        result_box = boxed(line)
        self.play(Create(result_box), run_time=36.48 - 35.98)

        # 36.48 -> 38.84: "it's not important how we get this result."
        self.play(Indicate(bt_label, scale_factor=0.95, color=MUTED), run_time=38.84 - 36.48)
        self.wait(40.0 - 38.84)

        # 40.00: the computation is erased.
        self.play(FadeOut(VGroup(bt_label, line, result_box)), run_time=0.5)
        self.wait(42.14 - 40.5)

        rows_y = (1.5, 0.0, -1.5)
        expr2, expr3, expr4 = [
            formula(f"(a+b)^{n}", color=c, size=F_MAIN).move_to([-1.2, y, 0])
            for n, y, c in zip((2, 3, 4), rows_y, (OBJ1, OBJ2, INK))
        ]

        # 42.14 -> 45.40: "number to the fourth power just as easily..."
        self.play(Write(expr4), run_time=1.5)
        self.wait(45.40 - 42.14 - 1.5)

        # 45.40 -> 46.82: "third power or the second power."
        self.play(Write(expr3), Write(expr2), run_time=46.82 - 45.40)
        self.wait(47.56 - 46.82)

        # 47.56 -> 52.10: "...in the case of the third power,"
        front = Square(side_length=0.75, color=OBJ2, stroke_width=W_CURVE)
        back = front.copy().shift(0.3 * UR)
        cube_icon = VGroup(front, back, *[
            Line(front.get_corner(c), back.get_corner(c), color=OBJ2, stroke_width=W_CURVE)
            for c in (UL, UR, DR, DL)
        ]).move_to([1.4, rows_y[1], 0])
        self.play(Create(cube_icon), run_time=2.0)
        self.wait(52.44 - 47.56 - 2.0)

        # 52.44 -> 53.82: "we had a picture that we could use."
        square_icon = Square(side_length=0.9, color=OBJ1, stroke_width=W_CURVE,
                             fill_color=OBJ1, fill_opacity=0.25).move_to([1.4, rows_y[0], 0])
        self.play(Create(square_icon), run_time=53.82 - 52.44)
        self.wait(54.34 - 53.82)

        # 54.34 -> 57.96: "In the fourth power case, we didn't have a picture."
        cross4 = Cross(Square(side_length=0.8), stroke_color=WRONG,
                       stroke_width=7).move_to([1.4, rows_y[2], 0])
        self.play(Create(cross4), run_time=1.5)
        self.wait(57.96 - 54.34 - 1.5)

        # 57.96 -> 61.38: "And what a tragedy it would have been..."
        self.play(
            Wiggle(cross4, scale_value=1.15, rotation_angle=0.02 * TAU),
            run_time=61.38 - 57.96,
        )

        # 61.38 -> 64.16: "...because we can't draw the picture."
        self.play(Indicate(expr4, scale_factor=1.2, color=BUILD), run_time=64.16 - 61.38)
        self.wait(64.70 - 64.16)
