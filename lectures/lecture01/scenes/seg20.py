"""
Sequence 20 -- "Equation of a line -- case parallel to the y-axis"
(definition). Source: lecture1_audio.mp3, interval [1691.50s, 1777.24s]
(target duration 85.74s; actual cut duration verified against
manim/lecture1_seg20_audio.mp3 = 85.74s, deviation 0.00s).
Timestamps: faster-whisper word-level timestamps,
lecture1_whisper_timestamps.json (same file as sequences 1-19).

Start bound (1691.50s) = start of "The next question that we'd like to
bring up is, in terms of a picture is worth a thousand words, is how do
you identify the straight line with an algebraic equation?" -- the
explicit verbal pivot into sequence 20, immediately following sequence
19's closing beat "Well, again, the textbook will bring out slopes in
more detail.", which ended at 1691.12s (excluded from seg19 per its own
docstring).

End bound (1777.24s) = end of "At any rate, this then becomes the
equation of a straight line." -- the closing beat of the parallel-to-
the-y-axis definition. The very next sentence (1777.84s, "If the
straight line is parallel to the y-axis, of course, the other
possibility is, what if the line isn't parallel to the x-axis?") is the
explicit verbal pivot toward sequence 21 (general case, point + slope,
Sec 79, Board 4, boxed formula m=(y-y1)/(x-x1)), so it is deliberately
excluded here.

Board reference (lecture1_photos.pdf, page index 1 [0-indexed], same
page as sequences 17-19's board photos). Decrypted with pikepdf (empty
user password opens the file) and rendered at 150 dpi with pdftoppm,
then cropped to the top-left panel, which is headed "Equations of
lines" (this heading covers both seg20 and seg21; the boxed formula
m=(y-y1)/(x-x1) at the bottom of the same panel belongs to seg21, not
reproduced here). The seg20 portion of that panel shows, top to bottom:
  - small x/y axes with a dashed vertical segment and a dashed
    horizontal segment meeting at a labeled point (a,0) on the x-axis
    (the dashed lines are the professor's construction marks showing
    the point through which the vertical line passes);
  - handwritten text "line || to y-axis";
  - "{(x,y): x=a} -> x=a" (the set-builder definition, underlined,
    with an arrow to the abbreviated form actually used in the
    textbook).
This is reproduced faithfully below: coordinate axes, a point (a,0), a
vertical line through it, the heading "line || to y-axis", and the
set-builder notation "{(x,y) : x=a}" with an arrow to "x=a". No board
content beyond this panel (e.g. the seg21 diagram/boxed formula on the
same board) is used here.

Timing correspondence table (t_local = t_absolute - 1691.50):

start_abs | end_abs | local_start | local_end | spoken cue (verbatim whisper) | visual action
1691.50 | 1694.06 | 0.00  | 2.56  | "The next question that we'd like to bring up is, in terms of" | Write title "Equations of lines"
1694.06 | 1697.12 | 2.56  | 5.62  | "a picture is worth a thousand words, is how do you"          | (title continues writing)
1697.12 | 1701.30 | 5.62  | 9.80  | "identify the straight line with an algebraic equation?"       | Indicate title
1701.70 | 1704.32 | 10.20 | 12.82 | "What do we mean by the equation of a straight line?"          | hold
1704.70 | 1707.04 | 13.20 | 15.54 | "Well, again, there are two possibilities."                    | Write "Two cases:"
1707.72 | 1711.64 | 16.22 | 20.14 | "The first possibility is that the line is parallel to the y-axis." | Write sub-heading "line || to y-axis"
1712.66 | 1720.18 | 21.16 | 28.68 | "If the line is parallel to the y-axis, if the line goes through the point a comma 0, notice that the only criteria" | Create axes, point (a,0) with dashed guide lines, and the vertical line through it
1720.18 | 1725.34 | 28.68 | 33.84 | "for the point to be on that line is that it's x coordinate equal a." | Indicate vertical line + point (a,0)
1726.36 | 1731.30 | 34.86 | 39.80 | "By the way, this is often abbreviated in the textbook as the line x equals a." | Write "{(x,y) : x=a}  ->  x=a"
1731.98 | 1736.24 | 40.48 | 44.74 | "Many a student says, how do you know this is a line? Why isn't this the point x equals a?" | Write caption "Why not just the POINT x=a?"
1736.72 | 1745.86 | 45.22 | 54.36 | "And here, again, is a good review of why we stress the language of sets. Here, again, is a good reason why we express the language of sets so strongly." | Indicate "{(x,y): x=a}" (the set-builder part)
1746.48 | 1765.94 | 54.98 | 74.44 | "Namely, go back to the universe of discourse here. When you see the set of all ordered pairs, x comma y, for which x equals a, this gives you the hint that you're talking about pairs of points, and that tells you that you have numbers in the plane, not on the line, not on the x-axis, a two-dimensional interpretation over here." | Highlight several distinct points (a, y_i) along the vertical line, each with a dot and coordinate label, to show the set has infinitely many elements
1766.66 | 1771.70 | 75.16 | 80.20 | "You see, if this set of all x such that x equals a, it would just be a point." | Fade in a contrasting 1-D number line with a single highlighted point "a" and the label "{x : x=a} = a point"
1771.86 | 1773.34 | 80.36 | 81.84 | "But notice the hint over here."                                | Indicate the "(x,y)" pair notation again
1773.34 | 1777.24 | 81.84 | 85.74 | "At any rate, this then becomes the equation of a straight line." | Box "x = a" as the final boxed result

Revision (style charter, assets/charte.py; timing unchanged): figure moved right; contrast number line moved to the left column.
"""

import sys
from pathlib import Path

from manim import *
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "assets"))
from charte import *


class Lecture1Seg20(Scene):
    def construct(self):
        COL = -3.8
        UNIT = 0.75
        A = 2  # position of the symbolic point a on the x-axis

        # t=0.00
        ttl = title("Equations of lines")
        self.play(Write(ttl), run_time=2.56)
        self.wait(3.06)
        self.play(Indicate(ttl, color=GOLD_T, scale_factor=1.08), run_time=4.18)
        self.wait(2.62)

        # t=13.20
        two_cases = body("Two cases:", MUTED).move_to([COL, 2.3, 0])
        self.play(Write(two_cases), run_time=2.34)

        # t=16.22
        self.wait(0.68)
        case1 = body(r"Line parallel ($\parallel$) to the $y$-axis").move_to([COL, 1.7, 0])
        self.play(Write(case1), run_time=3.92)

        # t=21.16
        self.wait(1.02)
        ax = axes([-2, 4, 1], [-2.5, 3.5, 1], 6 * UNIT, 6 * UNIT).move_to([2.7, -0.4, 0])
        names = VGroup(*axis_names(ax))
        dot_a = point(ax.c2p(A, 0))
        a_label = formula("(a,0)", color=OBJ1, size=F_LABEL).next_to(dot_a, DL, buff=0.1)
        vline = Line(ax.c2p(A, -2.5), ax.c2p(A, 3.4), color=OBJ1, stroke_width=W_CURVE)
        self.play(Create(ax), FadeIn(names), run_time=3.6)
        self.play(FadeIn(dot_a), Write(a_label), Create(vline), run_time=3.92)

        # t=28.68
        self.play(Indicate(vline, color=BUILD, scale_factor=1.03),
                  Indicate(dot_a, color=BUILD, scale_factor=1.4), run_time=5.16)

        # t=34.86
        self.wait(1.02)
        setb = formula(r"\{(x,y):x=a\}", r"\;\to\;", "x=a").move_to([COL, 0.7, 0])
        setb[2].set_color(OBJ1)
        self.play(Write(setb), run_time=4.94)

        # t=40.48
        self.wait(0.68)
        why = body(r"Why not just the \emph{point} $x=a$?", MUTED).move_to([COL, -0.15, 0])
        self.play(Write(why), run_time=4.26)

        # t=45.22
        self.wait(0.48)
        self.play(Indicate(setb[0], color=BUILD, scale_factor=1.1), run_time=9.14)

        # t=54.98: many points (a, y) on the line
        self.wait(0.54)
        dots, labels = VGroup(), VGroup()
        for y in [-2, -1, 1, 2, 3]:
            d = point(ax.c2p(A, y))
            dots.add(d)
            labels.add(formula(f"(a,{y})", color=OBJ1, size=F_LABEL).next_to(d, RIGHT, buff=0.15))
        self.play(
            LaggedStart(*[FadeIn(d, scale=1.5) for d in dots], lag_ratio=0.5),
            LaggedStart(*[Write(t) for t in labels], lag_ratio=0.5),
            run_time=19.46,
        )

        # t=75.16: contrast with one dimension
        self.wait(0.72)
        nl = NumberLine(x_range=[-1, 3, 1], length=3.2, color=MUTED,
                        stroke_width=W_AXIS, tick_size=0.07).move_to([COL, -1.15, 0])
        p = point(nl.n2p(A), BUILD)
        p_label = formula("a", color=BUILD, size=F_LABEL).next_to(p, UP, buff=0.12)
        contrast = formula(r"\{x:x=a\}\text{ is just a point}", color=BUILD,
                           size=F_LABEL).next_to(nl, DOWN, buff=0.25)
        self.play(Create(nl), FadeIn(p), Write(p_label), Write(contrast), run_time=5.04)

        # t=80.36
        self.wait(0.16)
        self.play(Indicate(setb[0], color=BUILD, scale_factor=1.12), run_time=1.48)

        # t=81.84
        self.wait(0.71)  # includes the original render-drift correction
        self.play(Create(boxed(setb[2])), run_time=3.90)
