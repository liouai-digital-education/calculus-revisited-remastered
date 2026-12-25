"""
Sequence 21 -- "Equation of a line -- general case" (definition).
Source: lecture1_audio.mp3, interval [1777.84s, 1837.94s]
(target duration 60.10s; actual cut duration verified against
manim/lecture1_seg21_audio.mp3 = 60.10s, deviation 0.00s).
Timestamps: faster-whisper word-level timestamps,
lecture1_whisper_timestamps.json (same file as sequences 1-20).

Start bound (1777.84s) = start of "If the straight line is parallel to
the y-axis, of course, the other possibility is, what if the line
isn't parallel to the x-axis?" -- the explicit verbal pivot into
sequence 21, immediately following sequence 20's closing beat "At any
rate, this then becomes the equation of a straight line.", which ended
at 1777.24s (excluded from seg20 per its own docstring).

End bound (1837.94s) = end of "And by the way, again, I think m's and
x1's and y1's tend to give you a bit of hardship at first until you
get used to them." -- the closing meta-remark on notation that still
belongs to the general-case definition (Sec 79). The very next
sentence (1838.22s, "Let's illustrate this thing with a specific
example.") is the explicit verbal pivot toward sequence 22 (complete
worked example, slope 3 through (2,5), Sec 80-86, Board 4 right side
"Example:"), so it is deliberately excluded here.

Board reference (lecture1_photos.pdf, page index 1 [0-indexed], same
page as sequences 17-20's board photos). Decrypted with pikepdf (empty
user password opens the file) and rendered at 200 dpi with pdftoppm,
then cropped to the top-left panel headed "Equations of lines" (shared
with seg20). The seg21 portion of that panel, below the "line || to
y-axis" material already used in seg20, shows: small x/y axes, a line
crossing them, two points marked on the line -- a lower one labeled
"(x1,y1)" and an upper one labeled "(x,y)" with "m" written next to it
-- and a boxed formula "m = (y-y1)/(x-x1)". This is reproduced
faithfully below: coordinate axes, a straight line, a fixed point
(x1,y1) and a variable point (x,y) on the line, and the boxed slope
formula m=(y-y1)/(x-x1). No board content beyond this panel (e.g. the
seg20 vertical-line diagram or the seg22 "Example:" panel on the same
board) is used here.

Timing correspondence table (t_local = t_absolute - 1777.84):

start_abs | end_abs | local_start | local_end | spoken cue (verbatim whisper) | visual action
1777.84 | 1785.08 | 0.00  | 7.24  | "If the straight line is parallel to the y-axis, of course, the other possibility is, what if the line isn't parallel to the x-axis?" | Write title "Equations of lines" + sub-heading "General case: line NOT || to y-axis"
1785.62 | 1791.16 | 7.78  | 13.32 | "And here, too, we say, OK, suppose we know a point on the line, and suppose we know the slope of the line." | Create axes + line, then fixed point (x1,y1) with label and slope tick "m"
1791.54 | 1798.80 | 13.70 | 20.96 | "What we will do is pick any other point in the plane, which we will label arbitrarily, x comma y, and see what" | Create the variable point (x,y) on the line, with label
1798.80 | 1801.68 | 20.96 | 23.84 | "equation x comma y has to satisfy." | Indicate point (x,y)
1801.68 | 1805.08 | 23.84 | 27.24 | "How do the coordinates have to be related to be on this line?" | hold (Indicate the line)
1805.56 | 1810.68 | 27.72 | 32.84 | "Well, we already know that slope does not depend on which two points you pick." | Indicate both points (x1,y1) and (x,y) together
1811.14 | 1816.60 | 33.30 | 38.76 | "Consequently, since the slope of this line is m, the slope must also be what?" | Write "slope = m" label near the line
1817.02 | 1822.36 | 39.18 | 44.52 | "y minus y1 over x minus x1, and this becomes the" | Write formula "(y-y1)/(x-x1)"
1822.36 | 1828.44 | 44.52 | 50.60 | "fundamental definition for the equation of a line which is not parallel to the y-axis." | Complete + box the formula "m = (y-y1)/(x-x1)"
1828.92 | 1837.94 | 51.08 | 60.10 | "And by the way, again, I think m's and x1's and y1's tend to give you a bit of hardship at first until you get used to them." | Indicate/highlight the subscripted symbols m, x1, y1 inside the boxed formula

Revision (style charter, assets/charte.py; timing unchanged): calculations to the right of the figure.
"""

import sys
from pathlib import Path

from manim import *
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "assets"))
from charte import *


class Lecture1Seg21(Scene):
    def construct(self):
        COL = 3.2
        UNIT = 0.7

        # t=0.00
        ttl = title("Equations of lines")
        sub = body(r"General case: line not parallel to the $y$-axis", MUTED).move_to([0, 2.5, 0])
        self.play(Write(ttl), run_time=3.6)
        self.play(Write(sub), run_time=3.64)

        # t=7.78
        self.wait(0.54)
        ax = axes([-3, 4, 1], [-2, 4, 1], 7 * UNIT, 6 * UNIT).move_to([-2.8, -0.65, 0])
        names = VGroup(*axis_names(ax))

        def f(x):
            return 0.8 * x + 0.6

        line = Line(ax.c2p(-2.8, f(-2.8)), ax.c2p(3.8, f(3.8)), color=INK, stroke_width=W_CURVE)
        dot1 = point(ax.c2p(1, f(1)), OBJ1)
        label1 = formula("(x_1,y_1)", color=OBJ1, size=F_LABEL).next_to(dot1, DR, buff=0.08)
        self.play(Create(ax), FadeIn(names), run_time=2.2)
        self.play(Create(line), FadeIn(dot1), Write(label1), run_time=3.32)

        # t=13.70
        self.wait(0.38)
        dot2 = point(ax.c2p(3, f(3)), OBJ2)
        label2 = formula("(x,y)", color=OBJ2, size=F_LABEL).next_to(dot2, UL, buff=0.08)
        m_tick = formula("m", color=INK, size=F_LABEL).next_to(
            ax.c2p(2.15, f(2.15)), DR, buff=0.08)
        self.play(FadeIn(dot2, scale=1.5), Write(label2), Write(m_tick), run_time=7.26)

        # t=20.96
        self.play(Indicate(dot2, color=OBJ2, scale_factor=1.5), run_time=2.88)
        self.play(Indicate(line, color=BUILD, scale_factor=1.02), run_time=3.40)

        # t=27.72
        self.wait(0.48)
        self.play(Indicate(VGroup(dot1, label1), color=OBJ1, scale_factor=1.3),
                  Indicate(VGroup(dot2, label2), color=OBJ2, scale_factor=1.3), run_time=5.12)

        # t=33.30: calculations to the right of the figure
        self.wait(0.46)
        slope = formula(r"\text{slope}=m").move_to([COL, 1.0, 0])
        self.play(Write(slope), run_time=5.46)

        # t=39.18
        self.wait(0.42)
        eq = formula("m", "=", r"{y-y_1 \over x-x_1}", size=F_MAIN).move_to([COL, -0.5, 0])
        self.play(Write(eq[2]), run_time=5.34)

        # t=44.52
        self.play(Write(eq[0]), Write(eq[1]), run_time=2.0)
        self.play(Create(boxed(eq)), run_time=4.08)

        # t=51.08
        self.wait(0.48)
        self.play(Indicate(eq[0], color=BUILD, scale_factor=1.3), run_time=2.5)
        self.play(Indicate(eq[2], color=BUILD, scale_factor=1.15), run_time=6.52)
