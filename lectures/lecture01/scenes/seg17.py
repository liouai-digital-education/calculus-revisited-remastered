"""
Sequence 17 -- "Analytic definition of slope" (definition).
Source: lecture1_audio.mp3, interval [1282.42s, 1447.08s] (target
duration 164.66s; actual cut duration verified against
manim/lecture1_seg17_audio.mp3 = 164.64s, deviation 0.02s).
Timestamps: faster-whisper word/segment-level timestamps,
lecture1_whisper_timestamps.json (same file as sequences 1-16).

Start bound (1282.42s) = start of "Once we've talked about why straight
lines are important, the next thing is how do we measure straight
lines?" -- the explicit verbal pivot into slope, deliberately excluded
from the end of sequence 16 (see lecture1_seg16.py docstring, which
closed at 1281.86s on "Well, enough about that.").

End bound (1447.08s) = end of "And that's why we picked the ratio."
This closes the similar-triangles argument for point-choice
independence (Sec 57-64 per lecture1_analysis_english.md item 17). The
very next sentence (1447.98s, "By the way, another way of talking
about ratio is if you look at delta y divided by delta x ... it
reminds you of a trigonometric relationship") is the explicit verbal
pivot into sequence 18 (slope as tan phi, Sec 65-66, Board 5 "m = tan
phi"), so it is deliberately excluded here and left for sequence 18.

Board reference (lecture1_photos.pdf, page 2 [0-indexed page 1],
bottom-left board, left-hand "slope:" panel). Inspected at high
resolution (crop + upscale). The panel actually reads/shows:
  "slope:" (underlined)
  A single straight line (hypotenuse) drawn diagonally, with TWO nested
  right triangles sharing that same hypotenuse: an outer, larger
  triangle whose lower-left vertex is labeled "(x1,y1)" and whose
  upper vertex (where the vertical leg meets the line) is labeled
  "(x2,y2)"; and a smaller, inner right triangle nested partway along
  the same line (a second, closer pair of points), demonstrating that
  a different choice of two points on the same line gives a similar
  triangle. This is the board's actual depiction of "independence from
  the choice of the two points (similar triangles)" (analysis item 17).
  Below the triangles:
    "rise/run = Δy/Δx = (y2-y1)/(x2-x1) = (y1-y2)/(x1-x2)"
  (the fourth, right-most fraction with swapped labels/signs is
  genuinely written on the board, matching the "double sign change"
  argument spoken at 1379-1393s).
  A second, separate small diagram further right on the same board
  (axes with a line through the origin, angle phi marked, "m = tan
  phi") belongs to sequence 18 and is NOT reproduced here.

Timing correspondence table (t_local = t_absolute - 1282.42):

start_abs | end_abs  | local_start | local_end | spoken cue (verbatim whisper) | visual action
1282.42 | 1288.42 | 0.00   | 6.00   | "Once we've talked about why straight lines are important, the next thing is how do we measure straight lines?" | Write title "Measuring the slant of a line"
1288.86 | 1291.10 | 6.44   | 8.68   | "See, another interesting point is something like this."                                | Indicate title (hold attention)
1291.70 | 1297.08 | 9.28   | 14.66  | "Many times, we know what something means subjectively, but we don't know what it means objectively." | Write caption "subjective -> objective?"
1297.74 | 1305.96 | 15.32  | 23.54  | "one way of finding a line is to know two points ... another way is to know one point and the slant." | Update caption "two points  OR  one point + slant"
1306.36 | 1309.48 | 23.94  | 27.06  | "how do you measure the slant of a line?"                                                | Create axes + a line of moderate slope
1310.10 | 1312.90 | 27.68  | 30.48  | "shall you say that the line is very slanty?"                                            | Write label "slanty?" near the line
1313.24 | 1318.96 | 30.82  | 36.54  | "how do you distinguish between slanty and very slanty?"                                 | Transform line to a steeper slope, relabel "very slanty?"
1319.42 | 1320.74 | 36.98  | 38.32  | "Steep and very steep."                                                                  | Relabel "steep?"
1321.38 | 1323.02 | 38.96  | 40.60  | "Very steep and very, very steep."                                                       | Transform line to an even steeper slope, relabel "very, very steep?"
1323.28 | 1327.50 | 40.86  | 45.08  | "We need something more objective ... we define the slope as follows."                  | FadeOut question labels, Write "slope:" (board label)
1328.26 | 1334.24 | 45.84  | 51.82  | "Given a line, we define the slope ... We pick any two points on the line."              | Reset to clean line, plot points (x1,y1) and (x2,y2) (board layout)
1334.90 | 1339.90 | 52.48  | 57.48  | "from those two points, we can measure ... the run of the line."                         | Draw horizontal leg (run), label "run"
1339.98 | 1347.46 | 57.56  | 65.04  | "how far you've gone this way, and the rise of the line, how much it's risen this way."  | Draw vertical leg (rise), label "rise"
1347.92 | 1353.70 | 65.50  | 71.28  | "we define the slope to be the rise divided by the run."                                 | Write "rise/run" under "slope:"
1355.46 | 1361.94 | 73.04  | 79.52  | "without the delta notation ... y2 minus y1 over x2 minus x1."                           | Extend formula "= Δy/Δx = (y2-y1)/(x2-x1)"
1362.58 | 1369.94 | 80.16  | 87.52  | "little problems ... should not depend on the picture ... self-contained analytically."  | Write caption "but: independent of the picture?"
1370.50 | 1379.24 | 88.08  | 96.82  | "what if I had labeled this point x2,y2, and this point x1,y1? What would have happened?"| Swap the (x1,y1)/(x2,y2) labels on the two points
1379.24 | 1386.52 | 96.82  | 104.10 | "as long as we keep the pair straight, it makes no difference whether you write this or whether you write this" | Write fourth term "= (y1-y2)/(x1-x2)"
1386.52 | 1393.20 | 104.10 | 110.78 | "in each case all you've done is change the sign, and negative over negative is positive"| Indicate the two minus signs (flash), Indicate ratio equality
1393.52 | 1399.30 | 111.10 | 116.88 | "our answer ... is objective enough so it does not depend on how the points are labeled." | Write caption "independent of point order"
1399.84 | 1408.68 | 117.42 | 126.26 | "who are you to say that we picked these two points? What if I came along and picked these two points?" | Add a second, closer pair of points on the same line (inner triangle)
1408.68 | 1421.06 | 126.26 | 138.64 | "computed the slope by taking this as my delta y and this as my delta x ... tragedy if the answer depended on which pair ... one slope." | Draw inner triangle's rise/run legs (dashed, second color), label Δy', Δx'
1423.62 | 1429.94 | 141.20 | 147.52 | "our high school training in geometry, similar triangles, motivates why we pick ratios." | Indicate both triangles together, caption "similar triangles"
1430.46 | 1445.44 | 148.04 | 163.02 | "delta y and this delta y may be different, and delta x and this delta x may be different, what is true is that the ratio ... is the same" | Write "Δy/Δx = Δy'/Δx'" below the figure
1445.78 | 1447.08 | 163.36 | 164.66 | "And that's why we picked the ratio."                                                    | FadeOut everything (closing beat, transition to sequence 18)

Revision (style charter, assets/charte.py; timing unchanged): figure moved right; slope = rise/run chain in a column left of the graph; ratio equality under the graph.
"""

import sys
from pathlib import Path

from manim import *
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "assets"))
from charte import *


class Lecture1Seg17(Scene):
    def construct(self):
        FIG = RIGHT * 2.6 + UP * 0.05
        COL = -3.7
        CAPTION_POS = RIGHT * 2.6 + UP * 2.5

        def make_axes():
            ax = axes([0, 6, 1], [0, 5, 1], 6.0, 3.5).move_to(FIG)
            return ax, VGroup(*axis_names(ax))

        # t=0.00
        ttl = title("Measuring the slant of a line")
        self.play(Write(ttl), run_time=6.00)
        self.wait(0.44)
        self.play(Indicate(ttl, color=GOLD_T, scale_factor=1.05), run_time=2.24)

        # t=9.28
        self.wait(0.60)
        caption = body(r"Subjective $\to$ objective?", MUTED).move_to(CAPTION_POS)
        self.play(Write(caption), run_time=5.38)

        # t=15.32
        self.wait(0.66)
        caption2 = body("Two points, or one point and the slant", MUTED).move_to(CAPTION_POS)
        self.play(Transform(caption, caption2), run_time=8.22)

        # t=23.94
        self.wait(0.40)
        ax, names = make_axes()

        def make_line(slope):
            end = min(4.2, 4.6 / slope)
            return Line(ax.c2p(0, 0), ax.c2p(end, end * slope), color=INK, stroke_width=W_CURVE)

        def tag(text, line):
            return body(text, MUTED, F_LABEL).next_to(line.get_end(), RIGHT, buff=0.25)

        demo_line = make_line(0.5)
        self.play(Create(ax), FadeIn(names), Create(demo_line), run_time=3.12)

        # t=27.68
        self.wait(0.62)
        q_label = tag("Slanty?", demo_line)
        self.play(Write(q_label), run_time=2.80)

        # t=30.82
        self.wait(0.34)
        steeper = make_line(1.1)
        self.play(Transform(demo_line, steeper),
                  Transform(q_label, tag("Very slanty?", steeper)), run_time=5.72)

        # t=36.98
        self.wait(0.44)
        self.play(Transform(q_label, tag("Steep?", steeper)), run_time=1.34)

        # t=38.96
        self.wait(0.64)
        steepest = make_line(2.2)
        self.play(Transform(demo_line, steepest),
                  Transform(q_label, tag("Very, very steep?", steepest)), run_time=1.64)

        # t=40.86: "we define the slope as follows"
        self.wait(0.26)
        row1 = formula(r"\text{slope}", "=", r"\dfrac{\text{rise}}{\text{run}}")
        row2 = formula("=", r"\dfrac{\Delta y}{\Delta x}=\dfrac{y_2-y_1}{x_2-x_1}")
        row3 = formula("=", r"\dfrac{y_1-y_2}{x_1-x_2}")
        row1.move_to([COL - 0.4, 1.4, 0])
        row2.next_to(row1, DOWN, buff=0.45)
        row2.shift(RIGHT * (row1[1].get_x() - row2[0].get_x()))
        row3.next_to(row2, DOWN, buff=0.45)
        row3.shift(RIGHT * (row1[1].get_x() - row3[0].get_x()))
        self.play(FadeOut(q_label), FadeOut(caption), FadeOut(demo_line),
                  FadeOut(ax), FadeOut(names), Write(row1[0]), run_time=4.22)

        # t=45.84: two points on the line
        self.wait(0.76)
        ax2, names2 = make_axes()

        def f(x):
            return 0.55 * x + 0.8

        x1, x2 = 1.6, 5.0
        P1, P2 = ax2.c2p(x1, f(x1)), ax2.c2p(x2, f(x2))
        main_line = Line(ax2.c2p(0.5, f(0.5)), ax2.c2p(5.6, f(5.6)),
                         color=INK, stroke_width=W_CURVE)
        dot1, dot2 = point(P1), point(P2)
        label1 = formula("(x_1,y_1)", color=OBJ1, size=F_LABEL).next_to(dot1, UL, buff=0.05)
        label2 = formula("(x_2,y_2)", color=OBJ1, size=F_LABEL).next_to(dot2, UL, buff=0.05)
        self.play(Create(ax2), FadeIn(names2), Create(main_line), FadeIn(dot1), FadeIn(dot2),
                  Write(label1), Write(label2), run_time=5.98)

        # t=52.48: run
        self.wait(0.66)
        corner = ax2.c2p(x2, f(x1))
        run_leg = Line(P1, corner, color=OBJ2, stroke_width=W_CURVE)
        run_label = body("run", OBJ2, F_LABEL).next_to(run_leg, DOWN, buff=0.12)
        self.play(Create(run_leg), Write(run_label), run_time=5.00)

        # t=57.56: rise
        self.wait(0.08)
        rise_leg = Line(corner, P2, color=OBJ2, stroke_width=W_CURVE)
        rise_label = body("rise", OBJ2, F_LABEL).next_to(rise_leg, RIGHT, buff=0.12)
        self.play(Create(rise_leg), Write(rise_label), run_time=7.48)

        # t=65.50
        self.wait(0.46)
        self.play(Write(VGroup(row1[1], row1[2])), run_time=5.78)

        # t=73.04
        self.wait(1.76)
        self.play(Write(row2), run_time=6.48)

        # t=80.16
        self.wait(0.64)
        caveat = body("But: independent of the picture?", MUTED).move_to(CAPTION_POS)
        self.play(Write(caveat), run_time=7.36)

        # t=88.08: swap the labels
        self.wait(0.56)
        s1 = formula("(x_2,y_2)", color=OBJ1, size=F_LABEL).move_to(label1)
        s2 = formula("(x_1,y_1)", color=OBJ1, size=F_LABEL).move_to(label2)
        self.play(Transform(label1, s1), Transform(label2, s2), run_time=8.74)

        # t=96.82
        self.play(Write(row3), run_time=7.28)

        # t=104.10
        self.play(Indicate(row3, color=BUILD, scale_factor=1.1),
                  Indicate(row2, color=BUILD, scale_factor=1.05), run_time=6.68)

        # t=111.10
        self.wait(0.32)
        caveat2 = body("Independent of point order", OBJ2).move_to(CAPTION_POS)
        self.play(Transform(caveat, caveat2), run_time=5.78)

        # t=117.42: another pair
        self.wait(0.54)
        x1b, x2b = 2.6, 4.0
        P1b, P2b = ax2.c2p(x1b, f(x1b)), ax2.c2p(x2b, f(x2b))
        dot1b, dot2b = point(P1b, BUILD), point(P2b, BUILD)
        self.play(FadeIn(dot1b), FadeIn(dot2b), run_time=8.84)

        # t=126.26
        cornerb = ax2.c2p(x2b, f(x1b))
        run_b = guide(P1b, cornerb, BUILD)
        rise_b = guide(cornerb, P2b, BUILD)
        run_bl = formula(r"\Delta x'", color=BUILD, size=F_LABEL).next_to(run_b, DOWN, buff=0.06)
        rise_bl = formula(r"\Delta y'", color=BUILD, size=F_LABEL).next_to(rise_b, RIGHT, buff=0.1)
        self.play(Create(run_b), Create(rise_b), Write(run_bl), Write(rise_bl), run_time=12.38)

        # t=141.20
        self.wait(2.56)
        caveat3 = body("Similar triangles", BUILD).move_to(CAPTION_POS)
        self.play(Indicate(VGroup(run_leg, rise_leg), color=OBJ2, scale_factor=1.05),
                  Indicate(VGroup(run_b, rise_b), color=BUILD, scale_factor=1.05),
                  Transform(caveat, caveat3), run_time=6.32)

        # t=148.04: ratio equality, under the graph
        self.wait(0.52)
        ratio_eq = formula(r"\dfrac{\Delta y}{\Delta x}=\dfrac{\Delta y'}{\Delta x'}")
        ratio_eq.move_to([FIG[0], -2.35, 0])
        self.play(Write(ratio_eq), run_time=14.98)

        # t=163.36
        self.wait(0.34)
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=1.30)
