"""
Sequence 8 -- "Limit of visualization: dimensions" (aside / caveat).
Source: lecture1_audio.mp3, interval [511.32s, 582.30s] (target duration
70.98s; actual cut duration 70.99s, see manim/seg08_audio_cut.mp3).
Timestamps: faster-whisper (word_timestamps=True),
lecture1_whisper_timestamps.json (same file as sequences 1-7).

Start bound (511.32s) = start of the word "But" opening "But again, observe
that I at no time needed a picture to visualize what was happening here.",
which is exactly the end bound of sequence 7 (see lecture1_seg07.py).

End bound (582.30s) = start of the word "Look" opening "Look at, for
example, the algebraic equation, a plus b squared.", which is where sequence
9 begins (Sec 29-32 of lecture1_analysis_english.md, the geometric proof of
(a+b)^2 via a square subdivided into 4 areas, Board 2 top right). Everything
strictly before that word belongs to sequence 8 (Sec 27-28): the purely oral
argument that (a) drawing the volume machine V = pi r^2 h already needs 3
dimensions (2 for the input pair (r,h), 1 for the output V), (b) an input
with 3 independent measurements would need 4 dimensions total and can no
longer be drawn, and (c) the transitional sentence "this happens in high
school algebra again" that bridges to sequence 9's algebraic analogy but
does not yet introduce it.

IMPORTANT -- no board for this segment: the professor makes this entire
argument orally (confirmed against lecture1_photos.pdf: nothing new appears
on Board 2 between the volume-machine diagram of sequence 7 and the
(a+b)^2 square of sequence 9). Consequently every visual below is an
ORIGINAL SCHEMATIC illustration of the spoken dimension-counting argument
(generic axes, dots, labelled counters), not a reconstruction of any board.
No formula or notation is invented beyond what is literally said (r, h, V,
"2 dimensions", "3 dimensions", "4 dimensions", the "1,000 words" quote).

Timing correspondence table (t_local = t_absolute - 511.32):

start_abs | end_abs | local_start | local_end | spoken cue (verbatim whisper)                                                                              | visual action
511.32 | 517.10 | 0.00  | 5.78  | "But again, observe that I at no time needed a picture to visualize what was happening here."                     | Write Text("No picture was needed so far") (title)
517.60 | 526.22 | 6.28  | 14.90 | "Of course, if I wanted a picture, I could try to plot this also, but notice now that my graph would probably need three dimensions to draw." | FadeOut title; Create schematic 2D plane (r,h axes) + vertical V axis, Write "3 dimensions?" label
527.68 | 528.44 | 15.36 | 17.12 | "And why would it need three dimensions?"                                                                          | Indicate the "3 dimensions?" label
528.92 | 532.20 | 17.60 | 20.88 | "Well, notice that my input has two independent measurements,"                                                    | Indicate the (r,h) plane axes
532.56 | 538.58 | 21.24 | 27.26 | "r and h, and therefore I would need two dimensions just to take care of r and h."                                 | Write Text("r, h  ->  2 dimensions")
538.58 | 541.48 | 27.26 | 30.16 | "Then I would need a third dimension to plot v."                                                                   | Write Text("+ V  ->  1 dimension"), Indicate vertical axis
542.32 | 542.98 | 31.00 | 31.66 | "And by the way, notice the next stage."                                                                           | Write Text("Next stage:")
544.72 | 549.52 | 33.40 | 38.20 | "If I had an input that consisted of three independent measurements,"                                              | Transform breakdown -> Write Text("3 measurements  ->  3 dimensions")
549.52 | 553.88 | 38.20 | 42.56 | "this would still make sense, but now I would be at a loss for the picture."                                       | Write Text("+ output  ->  1 dimension"); Write big red "4 total -- cannot draw" mark (cross)
554.82 | 559.88 | 43.50 | 48.56 | "In other words, what I'm trying to bring out next is the fact that whereas pictures are a tremendous help,"       | FadeOut dimension group; Write Text("Pictures are a tremendous help...")
555.26(519.16)/559.26 | 568.06 | 48.94 | 56.74 | "maybe a second subtitle to our lecture should have been, a picture is worth 1,000 words provided you can draw it." | Write subtitle quote (2 lines)
568.82 | 577.90 | 57.50 | 66.58 | "Because you see, if we needed three independent dimensions to locate the input and then a fourth one to locate the output, how would we draw the picture?" | Write Text("3 (input) + 1 (output) = 4 dimensions"); Write red cross "impossible to draw"
578.42 | 581.72 | 67.10 | 70.40 | "By the way, this happens in high school algebra again if you want to see the analogy."                            | FadeOut everything (transition to sequence 9's board)
581.72 | 582.30 | 70.40 | 70.98 | (trailing silence before "Look at, for example, the algebraic equation..." opens sequence 9, not treated here)     | wait -> end of scene

No content beyond these words is added: the (a+b)^2 geometric-proof segment
(Sec 29-32, sequence 9) is not treated here.
"""

from manim import *
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "assets"))
from charte import *
import numpy as np


class Lecture1Seg08(Scene):
    def construct(self):
        # 0.00 -> 5.78s (=511.32 -> 517.10):
        # "But again, observe that I at no time needed a picture to
        # visualize what was happening here."
        recap = title("No picture was needed so far")
        self.play(Write(recap), run_time=5.78)

        # 6.28 -> 14.90s (=517.60 -> 526.22):
        # "Of course, if I wanted a picture, I could try to plot this also,
        # but notice now that my graph would probably need three dimensions
        # to draw."
        self.wait(6.28 - 5.78)
        self.play(FadeOut(recap), run_time=0.4)

        # Schematic (not a board): 3D Cartesian frame (oblique projection)
        # with axes r, h (input pair) and V (output).
        o = np.array([-3.7, -0.7, 0.0])
        e_r = np.array([-0.62, -0.50, 0.0])   # toward the viewer
        e_h = np.array([1.0, 0.0, 0.0])
        e_v = np.array([0.0, 1.0, 0.0])

        def axis3d(e, units, step):
            arrow = Arrow(o, o + e * (units * step + 0.35), buff=0, color=MUTED,
                          stroke_width=W_AXIS, tip_length=TIP,
                          max_tip_length_to_length_ratio=1,
                          max_stroke_width_to_length_ratio=10)
            n = np.array([-e[1], e[0], 0.0]) / np.linalg.norm(e)
            ticks = VGroup(*[
                Line(o + e * k * step - 0.07 * n, o + e * k * step + 0.07 * n,
                     color=MUTED, stroke_width=W_AXIS)
                for k in range(1, units + 1)
            ])
            return VGroup(arrow, ticks)

        r_axis = axis3d(e_r, 4, 0.6)
        h_axis = axis3d(e_h, 4, 0.65)
        v_axis = axis3d(e_v, 4, 0.6)
        plane = Polygon(
            o, o + e_r * 2.4, o + e_r * 2.4 + e_h * 2.6, o + e_h * 2.6,
            stroke_color=OBJ1, stroke_width=W_BUILD,
            fill_color=OBJ1, fill_opacity=0.25,
        )
        r_label = formula("r", color=OBJ1, size=F_LABEL).next_to(r_axis[0].get_end(), LEFT, buff=0.15)
        h_label = formula("h", color=OBJ1, size=F_LABEL).next_to(h_axis[0].get_end(), RIGHT, buff=0.15)
        v_label = formula("V", color=OBJ2, size=F_LABEL).next_to(v_axis[0].get_end(), UP, buff=0.15)
        sketch = VGroup(plane, r_axis, h_axis, r_label, h_label, v_axis, v_label)

        q_label = body("3 dimensions?")
        q_label.move_to([3.2, 2.0, 0])

        self.play(
            Create(plane),
            Create(r_axis), Write(r_label),
            Create(h_axis), Write(h_label),
            Create(v_axis), Write(v_label),
            Write(q_label),
            run_time=14.90 - 6.28 - 0.4,
        )

        # 15.36 -> 17.12s (=527.68 -> 528.44):
        # "And why would it need three dimensions?"
        self.wait(15.36 - 14.90)
        self.play(Indicate(q_label, scale_factor=1.15, color=BUILD), run_time=17.12 - 15.36)

        # 17.60 -> 20.88s (=528.92 -> 532.20):
        # "Well, notice that my input has two independent measurements,"
        self.wait(17.60 - 17.12)
        self.play(
            Indicate(VGroup(plane, r_axis, h_axis, r_label, h_label), scale_factor=1.08, color=BUILD),
            run_time=20.88 - 17.60,
        )

        # 21.24 -> 27.26s (=532.56 -> 538.58):
        # "r and h, and therefore I would need two dimensions just to take
        # care of r and h."
        self.wait(21.24 - 20.88)
        breakdown1 = formula(r"r,\,h \;\to\; 2 \text{ dimensions}", color=OBJ1)
        breakdown1.move_to([3.2, 1.2, 0])
        self.play(Write(breakdown1), run_time=27.26 - 21.24)

        # 27.26 -> 30.16s (=538.58 -> 541.48):
        # "Then I would need a third dimension to plot v."
        breakdown2 = formula(r"+\; V \;\to\; 1 \text{ dimension}", color=OBJ2)
        breakdown2.next_to(breakdown1, DOWN, buff=0.3).align_to(breakdown1, LEFT)
        self.play(
            Write(breakdown2),
            Indicate(VGroup(v_axis, v_label), scale_factor=1.12, color=OBJ2),
            run_time=30.16 - 27.26,
        )

        breakdown_group = VGroup(breakdown1, breakdown2)

        # 30.16 -> 31.00s: trailing silence before next sentence.
        self.wait(31.00 - 30.16)

        # 31.00 -> 31.66s (=542.32 -> 542.98):
        # "And by the way, notice the next stage."
        next_stage = body("Next stage:", color=BUILD, size=F_SECTION)
        next_stage.move_to([3.2, -0.5, 0])
        self.play(
            FadeOut(q_label),
            Write(next_stage),
            run_time=31.66 - 31.00,
        )

        # 31.66 -> 33.40s: trailing silence.
        self.wait(33.40 - 31.66)

        # 33.40 -> 38.20s (=544.72 -> 549.52):
        # "If I had an input that consisted of three independent
        # measurements,"
        three_meas = formula(r"3 \text{ measurements} \;\to\; 3 \text{ dimensions}")
        three_meas.next_to(next_stage, DOWN, buff=0.35)
        self.play(Write(three_meas), run_time=38.20 - 33.40)

        # 38.20 -> 42.56s (=549.52 -> 553.88):
        # "this would still make sense, but now I would be at a loss for
        # the picture."
        plus_output = formula(r"+\; \text{output} \;\to\; 1 \text{ dimension}")
        plus_output.next_to(three_meas, DOWN, buff=0.25).align_to(three_meas, LEFT)
        cross = Cross(
            Square(side_length=0.35), stroke_color=WRONG, stroke_width=5
        )
        loss_label = body("at a loss for the picture", color=WRONG)
        VGroup(cross, loss_label).arrange(RIGHT, buff=0.25).next_to(plus_output, DOWN, buff=0.35)
        self.play(
            Write(plus_output),
            Create(cross),
            Write(loss_label),
            run_time=42.56 - 38.20,
        )

        stage2_group = VGroup(next_stage, three_meas, plus_output, cross, loss_label)

        # 43.50 -> 48.56s (=554.82 -> 559.88):
        # "In other words, what I'm trying to bring out next is the fact
        # that whereas pictures are a tremendous help,"
        self.wait(43.50 - 42.56)
        self.play(
            FadeOut(sketch), FadeOut(breakdown_group), FadeOut(stage2_group),
            run_time=0.5,
        )
        help_line = body(r"Pictures are a tremendous help\dots")
        help_line.move_to(UP * 1.2)
        self.play(Write(help_line), run_time=48.56 - 43.50 - 0.5)

        # 48.94 -> 56.74s (=559.26 -> 568.06):
        # "maybe a second subtitle to our lecture should have been, a
        # picture is worth 1,000 words provided you can draw it."
        self.wait(48.94 - 48.56)
        subtitle1 = body("``A picture is worth 1,000 words''", size=F_SECTION)
        subtitle2 = body("--- provided you can draw it.", size=F_SECTION)
        subtitle1.next_to(help_line, DOWN, buff=0.6)
        subtitle2.next_to(subtitle1, DOWN, buff=0.3)
        self.play(Write(subtitle1), Write(subtitle2), run_time=56.74 - 48.94)

        subtitle_group = VGroup(help_line, subtitle1, subtitle2)

        # 57.50 -> 66.58s (=568.82 -> 577.90):
        # "Because you see, if we needed three independent dimensions to
        # locate the input and then a fourth one to locate the output, how
        # would we draw the picture?"
        self.wait(57.50 - 56.74)
        self.play(subtitle_group.animate.to_edge(UP, buff=0.5), run_time=0.6)
        formula_line = formula(
            r"3 \text{ (input)} + 1 \text{ (output)} = 4 \text{ dimensions}",
            size=F_MAIN,
        )
        formula_line.move_to(ORIGIN)
        big_cross = Cross(
            Square(side_length=0.8), stroke_color=WRONG, stroke_width=7
        )
        impossible_label = body("impossible to draw", color=WRONG)
        VGroup(big_cross, impossible_label).arrange(RIGHT, buff=0.3).next_to(formula_line, DOWN, buff=0.6)
        self.play(
            Write(formula_line),
            run_time=(66.58 - 57.50 - 0.6) * 0.55,
        )
        self.play(
            Create(big_cross),
            Write(impossible_label),
            run_time=(66.58 - 57.50 - 0.6) * 0.45,
        )

        # 67.10 -> 70.40s (=578.42 -> 581.72):
        # "By the way, this happens in high school algebra again if you
        # want to see the analogy."
        self.wait(67.10 - 66.58)
        self.play(
            FadeOut(subtitle_group), FadeOut(formula_line),
            FadeOut(big_cross), FadeOut(impossible_label),
            run_time=70.40 - 67.10,
        )

        # 70.40 -> 70.98s: trailing silence before "Look at, for example,
        # the algebraic equation, a plus b squared" opens sequence 9 (not
        # treated here).
        self.wait(70.98 - 70.40)
