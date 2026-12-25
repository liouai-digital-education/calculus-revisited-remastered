"""
Sequence 9 -- "Algebraic analogy: square of (a+b)" (worked example with
geometric proof).
Source: lecture1_audio.mp3, interval [582.30s, 647.11s] (target duration
64.81s; actual cut duration 64.81s, see manim/seg09_audio_cut.mp3).
Timestamps: faster-whisper word-level timestamps,
lecture1_whisper_timestamps.json (same file as sequences 1-8).

Start bound (582.30s) = start of the word "Look" opening "Look at, for
example, the algebraic equation, a plus b squared.", the exact end bound of
sequence 8 (see lecture1_seg08.py).

End bound (647.11s) = start of the word "By" opening "By the way, we could
continue this with a cube over here.", which opens sequence 10 (Sec 33, the
extension to (a+b)^3). Everything strictly before that word belongs to
sequence 9 (Sec 29-32): the algebraic identity (a+b)^2 = a^2+2ab+b^2 and its
geometric proof via a square of side (a+b) subdivided into 4 areas.

Board content reused (lecture1_photos.pdf, Board 2, top right, verified by
direct inspection of the rasterized photo):
  (a+b)^2
  a^2 + 2ab + b^2
  a 2x2 grid, column headers "a", "b" and row headers "a", "b", with cells
  (reading the photo row by row): top-left = a^2, top-right = ab,
  bottom-left = ab, bottom-right = b^2.
NOTE: in the actual photographed board (not the OCR transcription quoted in
lecture1_analysis_english.md) the equation reads cleanly "a^2+2ab+b^2" --
no stray "r" is visible in the raw image; the analysis document's note
about an OCR artifact is preserved here purely as documentation, and the
clean formula a^2+2ab+b^2 is what is reproduced below, consistent with both
the board photo and the audio (Sec 29, "a squared plus 2ab plus b squared").

Timing correspondence table (t_local = t_absolute - 582.30):

start_abs | end_abs | local_start | local_end | spoken cue (verbatim whisper) | visual action
582.30 | 585.64 | 0.00  | 3.34  | "Look at, for example, the algebraic equation, a plus b squared."        | Write MathTex("(a+b)^2")
586.06 | 591.20 | 3.76  | 8.90  | "We learn in algebra that this is a squared plus 2ab plus b squared."    | TransformMatchingTex -> "(a+b)^2 = a^2+2ab+b^2"
591.94 | 596.64 | 9.64  | 14.34 | "Observe that we do not need to have a picture to understand how this works." | Indicate(equation) -- stands on its own
597.22 | 605.11 | 14.92 | 22.81 | "Oh, to be sure, if we had a picture, we get a tremendous amount of insight as to what's happening here." | Write small note "...but a picture gives insight"
605.37 | 609.37 | 23.07 | 27.07 | "Namely, let's visualize a square whose side is a plus b."               | Create big Square; Write side labels "a+b" (top brace, left brace)
609.99 | 616.51 | 27.69 | 34.21 | "On the one hand, you see, the area of the square would be a plus b squared, you see, the side squared." | Write label "area = (a+b)^2" next to square
617.05 | 620.23 | 34.75 | 37.93 | "On the other hand, if we now subdivide this figure this way,"          | Create the horizontal+vertical dividing lines (cross split)
620.81 | 624.31 | 38.51 | 42.01 | "we see that that same square is made up of four pieces,"               | LaggedStart Indicate on the 4 sub-rectangles
624.77 | 626.97 | 42.47 | 44.67 | "having one piece of area a squared,"                                    | Write "a^2" label in top-left cell
627.73 | 629.79 | 45.43 | 47.49 | "two pieces of area ab,"                                                 | Write "ab" labels in top-right and bottom-left cells
630.37 | 632.49 | 48.07 | 50.19 | "and one piece of area b squared."                                       | Write "b^2" label in bottom-right cell
632.87 | 639.55 | 50.57 | 57.25 | "And so we see, on the other hand, that the area of the square is a squared plus 2ab plus b squared." | Write summary equation "a^2+2ab+b^2" below the square
640.37 | 646.41 | 58.07 | 64.11 | "And so, again, observe that whereas this stands on its own two legs, the picture helps us quite a bit." | Indicate both the top equation and the square+summary together
646.41 | 647.11 | 64.11 | 64.81 | (trailing silence before "By the way, we could continue this with a cube over here" opens sequence 10, not treated here) | wait -> end of scene

No content beyond these words/board elements is added: the cube extension
(Sec 33, sequence 10) is not treated here.
"""

from manim import *
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "assets"))
from charte import *


class Lecture1Seg09(Scene):
    def construct(self):
        # ------------------------------------------------------------
        # 0.00 -> 3.34s (=582.30 -> 585.64):
        # "Look at, for example, the algebraic equation, a plus b squared."
        # ------------------------------------------------------------
        full_eq = formula("(a+b)^2", "=", "a^2+2ab+b^2", size=F_MAIN)
        full_eq.to_edge(UP, buff=0.4)
        lhs = full_eq[0].copy().set_x(0)
        self.play(Write(lhs), run_time=3.34)

        # 3.34 -> 3.76s: trailing silence.
        self.wait(3.76 - 3.34)

        # ------------------------------------------------------------
        # 3.76 -> 8.90s (=586.06 -> 591.20):
        # "We learn in algebra that this is a squared plus 2ab plus b
        # squared."
        # ------------------------------------------------------------
        # Move the left side first, then write the rest (no overlap).
        self.play(lhs.animate.move_to(full_eq[0]), run_time=1.0)
        self.play(Write(full_eq[1:]), run_time=8.90 - 3.76 - 1.0)
        self.remove(lhs)
        self.add(full_eq)

        # 8.90 -> 9.64s: trailing silence.
        self.wait(9.64 - 8.90)

        # ------------------------------------------------------------
        # 9.64 -> 14.34s (=591.94 -> 596.64):
        # "Observe that we do not need to have a picture to understand how
        # this works."
        # ------------------------------------------------------------
        self.play(Indicate(full_eq, scale_factor=1.1, color=BUILD), run_time=14.34 - 9.64)

        # 14.34 -> 14.92s: trailing silence.
        self.wait(14.92 - 14.34)

        # ------------------------------------------------------------
        # 14.92 -> 22.81s (=597.22 -> 605.11):
        # "Oh, to be sure, if we had a picture, we get a tremendous amount
        # of insight as to what's happening here."
        # ------------------------------------------------------------
        insight_note = body(r"\dots but a picture gives a lot of insight", color=MUTED)
        insight_note.next_to(full_eq, DOWN, buff=0.5)
        self.play(Write(insight_note), run_time=22.81 - 14.92)

        # 22.81 -> 23.07s: trailing silence.
        self.wait(23.07 - 22.81)

        # ------------------------------------------------------------
        # 23.07 -> 27.07s (=605.37 -> 609.37):
        # "Namely, let's visualize a square whose side is a plus b."
        # ------------------------------------------------------------
        self.play(FadeOut(insight_note), run_time=0.4)

        a_len, b_len = 2.2, 1.4
        side = a_len + b_len
        square = Square(side_length=side, color=INK, stroke_width=W_CURVE)
        square.move_to(LEFT * 3.0 + DOWN * 0.9)

        top_brace = Brace(square, UP, buff=0.15)
        top_brace_label = formula("a+b").next_to(top_brace, UP, buff=0.1)

        self.play(
            Create(square),
            GrowFromCenter(top_brace),
            Write(top_brace_label),
            run_time=27.07 - 23.07 - 0.4,
        )

        # 27.07 -> 27.69s: trailing silence.
        self.wait(27.69 - 27.07)

        # ------------------------------------------------------------
        # 27.69 -> 34.21s (=609.99 -> 616.51):
        # "On the one hand, you see, the area of the square would be a
        # plus b squared, you see, the side squared."
        # ------------------------------------------------------------
        # Both lines of the area computation sit to the right of the figure.
        area_label = formula(r"\text{area}", "=", "(a+b)^2", size=F_MAIN)
        area_label.move_to([2.6, -0.4, 0])
        self.play(Write(area_label), run_time=34.21 - 27.69)

        # 34.21 -> 34.75s: trailing silence.
        self.wait(34.75 - 34.21)

        # ------------------------------------------------------------
        # 34.75 -> 37.93s (=617.05 -> 620.23):
        # "On the other hand, if we now subdivide this figure this way,"
        # ------------------------------------------------------------
        # Dividing lines: vertical line at x = a_len from left edge,
        # horizontal line at b_len from bottom edge (so the top-left cell
        # is a-by-a, matching the board's layout).
        left_x = square.get_left()[0]
        top_y = square.get_top()[1]
        bottom_y = square.get_bottom()[1]

        v_line = Line(
            [left_x + a_len, top_y, 0], [left_x + a_len, bottom_y, 0], color=INK
        )
        h_line = Line(
            [left_x, bottom_y + b_len, 0], [left_x + side, bottom_y + b_len, 0],
            color=WHITE,
        )
        self.play(Create(v_line), Create(h_line), run_time=37.93 - 34.75)

        # 37.93 -> 38.51s: trailing silence.
        self.wait(38.51 - 37.93)

        # Build the 4 sub-rectangles as separate mobjects for later
        # highlighting/labeling (geometry only, no labels yet).
        top_left = Rectangle(width=a_len, height=a_len, color=WHITE)
        top_left.move_to([left_x + a_len / 2, bottom_y + b_len + a_len / 2, 0])
        top_right = Rectangle(width=b_len, height=a_len, color=WHITE)
        top_right.move_to([left_x + a_len + b_len / 2, bottom_y + b_len + a_len / 2, 0])
        bottom_left = Rectangle(width=a_len, height=b_len, color=WHITE)
        bottom_left.move_to([left_x + a_len / 2, bottom_y + b_len / 2, 0])
        bottom_right = Rectangle(width=b_len, height=b_len, color=WHITE)
        bottom_right.move_to([left_x + a_len + b_len / 2, bottom_y + b_len / 2, 0])

        # ------------------------------------------------------------
        # 38.51 -> 42.01s (=620.81 -> 624.31):
        # "we see that that same square is made up of four pieces,"
        # ------------------------------------------------------------
        self.play(
            LaggedStart(
                Indicate(top_left, color=BUILD, scale_factor=1.03),
                Indicate(top_right, color=BUILD, scale_factor=1.03),
                Indicate(bottom_left, color=BUILD, scale_factor=1.03),
                Indicate(bottom_right, color=BUILD, scale_factor=1.03),
                lag_ratio=0.25,
            ),
            run_time=42.01 - 38.51,
        )

        # 42.01 -> 42.47s: trailing silence.
        self.wait(42.47 - 42.01)

        # ------------------------------------------------------------
        # 42.47 -> 44.67s (=624.77 -> 626.97):
        # "having one piece of area a squared,"
        # ------------------------------------------------------------
        label_tl = formula("a^2", size=F_MAIN).move_to(top_left.get_center())
        self.play(Write(label_tl), run_time=44.67 - 42.47)

        # 44.67 -> 45.43s: trailing silence.
        self.wait(45.43 - 44.67)

        # ------------------------------------------------------------
        # 45.43 -> 47.49s (=627.73 -> 629.79):
        # "two pieces of area ab,"
        # ------------------------------------------------------------
        label_tr = formula("ab").move_to(top_right.get_center())
        label_bl = formula("ab").move_to(bottom_left.get_center())
        self.play(Write(label_tr), Write(label_bl), run_time=47.49 - 45.43)

        # 47.49 -> 48.07s: trailing silence.
        self.wait(48.07 - 47.49)

        # ------------------------------------------------------------
        # 48.07 -> 50.19s (=630.37 -> 632.49):
        # "and one piece of area b squared."
        # ------------------------------------------------------------
        label_br = formula("b^2").move_to(bottom_right.get_center())
        self.play(Write(label_br), run_time=50.19 - 48.07)

        # 50.19 -> 50.57s: trailing silence.
        self.wait(50.57 - 50.19)

        # ------------------------------------------------------------
        # 50.57 -> 57.25s (=632.87 -> 639.55):
        # "And so we see, on the other hand, that the area of the square is
        # a squared plus 2ab plus b squared."
        # ------------------------------------------------------------
        summary_eq = formula("=", "a^2+2ab+b^2", size=F_MAIN)
        summary_eq.next_to(area_label, DOWN, buff=0.45)
        summary_eq.shift(RIGHT * (area_label[1].get_x() - summary_eq[0].get_x()))
        summary_eq[1].shift(RIGHT * 0.25)
        result_box = boxed(summary_eq[1])
        self.play(Write(summary_eq), run_time=57.25 - 50.57 - 0.8)
        self.play(Create(result_box), run_time=0.8)

        # 57.25 -> 58.07s: trailing silence.
        self.wait(58.07 - 57.25)

        # ------------------------------------------------------------
        # 58.07 -> 64.11s (=640.37 -> 646.41):
        # "And so, again, observe that whereas this stands on its own two
        # legs, the picture helps us quite a bit."
        # ------------------------------------------------------------
        geometry_group = VGroup(
            square, top_brace, top_brace_label, v_line, h_line,
            label_tl, label_tr, label_bl, label_br,
        )
        self.play(
            Indicate(full_eq, scale_factor=1.08, color=BUILD),
            Indicate(geometry_group, scale_factor=1.03, color=BUILD),
            run_time=64.11 - 58.07,
        )

        # 64.11 -> 64.81s: trailing silence before "By the way, we could
        # continue this with a cube over here" opens sequence 10 (not
        # treated here).
        self.wait(64.81 - 64.11)
