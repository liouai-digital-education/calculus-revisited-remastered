"""
Sequence 18 -- "Slope as trigonometric tangent" (reformulation, with caveat).
Source: lecture1_audio.mp3, interval [1447.98s, 1524.66s] (target duration
76.68s; actual cut duration verified against manim/lecture1_seg18_audio.mp3
= 76.68s, deviation 0.00s).
Timestamps: faster-whisper segment-level timestamps,
lecture1_whisper_timestamps.json (same file as sequences 1-17).

Start bound (1447.98s) = start of "By the way, another way of talking
about ratio is if you look at delta y divided by delta x and you've had
some trigonometry, it reminds you of a trigonometric relationship." --
the explicit verbal pivot away from the similar-triangles argument
(closing sequence 17, which ended at 1447.08s on "And that's why we
picked the ratio.", deliberately excluding this sentence from seg17
per its own docstring).

End bound (1524.66s) = end of "... to get some other interesting
results." The very next sentence (1525.10s, "Namely, the question that
might come up is, can we study the slopes of two different lines very
conveniently in terms of our definition of slope?") is the explicit
verbal pivot into sequence 19 (angle between two lines l1, l2; Sec
67-72, Board 5 right-hand side), so it is deliberately excluded here.

Board reference (lecture1_photos.pdf, page index 1 [0-indexed], the
same bottom-left board used for sequence 17's "slope:" panel).
Inspected at high resolution (4x render + crop + 2x upscale). Directly
below the "rise/run = Δy/Δx = ..." triangle panel (already reproduced
in seg17), the SAME board shows a second, separate small diagram,
deliberately excluded from seg17 and reproduced here:
  - a small pair of axes (x and y, both with arrowheads);
  - a straight line through the origin, going up and to the right,
    with a short tick mark near the origin on each axis (denoting
    equal unit length on x and y);
  - the angle between the line and the positive x-axis marked with an
    arc and labeled "phi" (OCR/handwriting rendered ambiguously as
    "alpha"/"phi"-like glyph -- confirmed as phi by the transcript
    at 1478.36s: "phi is the angle that the straight line makes with
    the positive x-axis");
  - below the diagram, the label "m = tan phi".
This is the board's actual depiction of item 18 in
lecture1_analysis_english.md ("Slope as trigonometric tangent").
The right-hand part of the same board (two lines l1, l2, angle
difference formula, boxed perpendicularity result) belongs to
sequence 19 and is NOT reproduced here.

Timing correspondence table (t_local = t_absolute - 1447.98):

start_abs | end_abs | local_start | local_end | spoken cue (verbatim whisper) | visual action
1447.98 | 1450.98 | 0.00  | 3.00  | "By the way, another way of talking about ratio is if"                      | Write title "Slope as a trigonometric tangent"
1450.98 | 1454.40 | 3.00  | 6.42  | "you look at delta y divided by delta x and you've had some"               | Create axes + line + dashed Δx/Δy legs (recap)
1454.40 | 1456.66 | 6.42  | 8.68  | "trigonometry, it reminds you of a"                                         | Indicate Δx/Δy legs
1456.66 | 1457.94 | 8.68  | 9.96  | "trigonometric relationship."                                               | Write caption "trigonometric relationship?"
1459.04 | 1462.90 | 11.06 | 14.92 | "Namely, you look at delta y, you look at delta x, and"                     | Create angle arc phi at origin + label "phi"
1462.90 | 1465.66 | 14.92 | 17.68 | "you say, my, isn't that just the tangent of this"                          | Indicate angle arc + Δx/Δy legs together
1465.66 | 1466.44 | 17.68 | 18.46 | "particular angle?"                                                         | Indicate phi label
1466.94 | 1468.18 | 18.96 | 20.20 | "Couldn't I define the slope?"                                              | Write text "define slope via phi?"
1468.66 | 1471.36 | 20.68 | 23.38 | "And by the way, the general symbol for slope, for better"                  | Write symbol "m" near slope caption
1471.36 | 1473.28 | 23.38 | 25.30 | "or for worse, just happens to be the letter m."                            | Finish "m = slope" label
1473.70 | 1477.80 | 25.72 | 29.82 | "Why couldn't I define m to be the tangent of phi?"                         | Write boxed formula "m = tan phi"
1478.36 | 1481.38 | 30.38 | 33.40 | "And where phi is the angle that the straight line makes"                   | Indicate phi arc + line together
1481.38 | 1482.62 | 33.40 | 34.64 | "with the positive x-axis."                                                 | Indicate positive x-axis segment
1482.96 | 1485.04 | 34.98 | 37.06 | "And of course, there is a little subtlety here that"                       | Write caption "a subtlety..."
1485.04 | 1486.06 | 37.06 | 38.08 | "we should pay attention to."                                               | Indicate caption
1486.50 | 1489.82 | 38.52 | 41.84 | "This would be an ambiguous definition if the scale on"                     | Transform caption -> "ambiguous if scales differ"
1489.82 | 1491.78 | 41.84 | 43.80 | "the x and the y-axis were not the same."                                   | Show uneven tick marks appearing on x/y axes
1492.32 | 1494.92 | 44.34 | 46.94 | "In other words, notice that by changing the scale here, I"                 | Stretch y-axis/line vertically (distorted copy), angle label -> phi'
1494.92 | 1497.44 | 46.94 | 49.46 | "can distort the same analytic information."                                | Write caption "same Δy/Δx, different phi!"
1498.30 | 1502.18 | 50.32 | 54.20 | "So if I agree, however, that the unit on the x-axis is the"                | Transform back to equal-scale axes/line
1502.18 | 1506.08 | 54.20 | 58.10 | "same as the unit on the y-axis, then I can say, OK, the"                   | Restore phi label and angle arc
1506.08 | 1508.64 | 58.10 | 60.66 | "slope is also tangent of the angle phi."                                   | Indicate "m = tan phi" formula in green (re-affirmed)
1509.24 | 1512.88 | 61.26 | 64.90 | "I much prefer to say it's delta y divided by delta x, because"             | Highlight Δy/Δx formula green, dim "m = tan phi"
1512.88 | 1515.30 | 64.90 | 67.32 | "then if I forget the scale, I'm still in no trouble."                      | Write caption "scale-invariant" next to Δy/Δx
1516.00 | 1519.98 | 68.02 | 72.00 | "On the other hand, if we use the tangent definition, we"                   | Write caption "but tan phi unlocks trigonometry..."
1519.98 | 1523.30 | 72.00 | 75.32 | "can utilize all we know about trigonometry to get some"                    | Finish caption, Indicate
1523.30 | 1524.66 | 75.32 | 76.68 | "other interesting results."                                                | FadeOut everything (transition to sequence 19)

Revision (style charter, assets/charte.py; timing unchanged): equal units on both axes; slope formula on one framed line; LaTeX varphi everywhere.
"""

import sys
from pathlib import Path

from manim import *
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "assets"))
from charte import *


class Lecture1Seg18(Scene):
    def construct(self):
        COL = 3.4
        CAPTION_POS = np.array([COL, -2.4, 0])
        BOTTOM = -2.5
        UNIT = 0.7
        M = 0.75

        def make_axes(y_stretch=1.0):
            ax = axes([0, 7, 1], [0, 5, 1], 7 * UNIT, 5 * UNIT * y_stretch)
            ax.shift(np.array([-5.1, BOTTOM, 0]) - ax.c2p(0, 0))
            return ax

        def make_line(ax):
            return Line(ax.c2p(0, 0), ax.c2p(6.2, 6.2 * M), color=INK, stroke_width=W_CURVE)

        def make_arc(ax):
            o = ax.c2p(0, 0)
            return Angle(Line(o, ax.c2p(1, 0)), Line(o, ax.c2p(4, 4 * M)),
                         radius=0.9, color=OBJ2, stroke_width=W_CURVE)

        def make_phi(ax, text):
            o = ax.c2p(0, 0)
            d = ax.c2p(4, 4 * M) - o
            a = np.arctan2(d[1], d[0]) / 2
            return formula(text, color=OBJ2).move_to(o + 1.28 * np.array([np.cos(a), np.sin(a), 0]))

        def make_units(ax):
            return VGroup(
                Line(ax.c2p(0, 0), ax.c2p(1, 0), color=BUILD, stroke_width=8),
                Line(ax.c2p(0, 0), ax.c2p(0, 1), color=BUILD, stroke_width=8),
            )

        def cap(text, color=MUTED):
            return body(text, color).move_to(CAPTION_POS)

        # t=0.00
        ttl = title("Slope as a trigonometric tangent")
        self.play(Write(ttl), run_time=3.00)

        # t=3.00
        ax = make_axes()
        names = VGroup(*axis_names(ax))
        line = make_line(ax)
        P1, P2 = ax.c2p(2.4, 2.4 * M), ax.c2p(5.6, 5.6 * M)
        corner = ax.c2p(5.6, 2.4 * M)
        run_leg, rise_leg = guide(P1, corner, OBJ1), guide(corner, P2, OBJ1)
        dx = formula(r"\Delta x", color=OBJ1, size=F_LABEL).next_to(run_leg, DOWN, buff=0.12)
        dy = formula(r"\Delta y", color=OBJ1, size=F_LABEL).next_to(rise_leg, RIGHT, buff=0.12)
        self.play(Create(ax), FadeIn(names), Create(line), Create(run_leg), Create(rise_leg),
                  Write(dx), Write(dy), run_time=3.42)

        # t=6.42
        self.play(Indicate(run_leg, color=OBJ1, scale_factor=1.1),
                  Indicate(rise_leg, color=OBJ1, scale_factor=1.1), run_time=2.26)

        # t=8.68
        caption = cap("Trigonometric relationship?")
        self.play(Write(caption), run_time=1.28)

        # t=11.06
        self.wait(1.10)
        arc = make_arc(ax)
        phi = make_phi(ax, r"\varphi")
        self.play(Create(arc), Write(phi), run_time=3.86)

        # t=14.92
        self.play(Indicate(arc, color=OBJ2, scale_factor=1.1),
                  Indicate(run_leg, color=OBJ1, scale_factor=1.05),
                  Indicate(rise_leg, color=OBJ1, scale_factor=1.05), run_time=2.76)
        self.play(Indicate(phi, color=OBJ2, scale_factor=1.3), run_time=0.78)

        # t=18.96
        self.wait(0.50)
        self.play(Transform(caption, cap(r"Define the slope via $\varphi$?")), run_time=1.24)

        # t=20.68: the slope formula stays on a single line
        self.wait(0.48)
        slope_line = formula("m", size=F_MAIN).move_to([COL, 0.9, 0])
        self.play(Write(slope_line), run_time=2.70)
        named = formula(r"m = \text{slope}", size=F_MAIN).move_to(slope_line)
        self.play(Transform(slope_line, named), run_time=1.92)

        # t=25.72
        self.wait(0.42)
        tan_f = formula(r"m = \text{slope} = \tan\varphi", size=F_MAIN).move_to(slope_line)
        box = boxed(tan_f)
        self.play(Transform(slope_line, tan_f), Create(box), run_time=4.10)

        # t=30.38
        self.wait(0.56)
        self.play(Indicate(arc, color=OBJ2, scale_factor=1.1),
                  Indicate(line, color=INK, scale_factor=1.02), run_time=3.02)

        # t=33.40: positive x-axis
        x_seg = Line(ax.c2p(0, 0), ax.c2p(7, 0), color=BUILD, stroke_width=W_CURVE)
        self.play(ShowPassingFlash(x_seg, time_width=1.2), run_time=1.24)

        # t=34.98
        self.wait(0.34)
        self.play(Transform(caption, cap("A subtlety...")), run_time=2.08)
        self.play(Indicate(caption, color=BUILD, scale_factor=1.1), run_time=1.02)

        # t=38.52
        self.wait(0.44)
        self.play(Transform(caption, cap("Ambiguous if the scales differ", WRONG)), run_time=3.32)

        # t=41.84: unit length on each axis
        units = make_units(ax)
        self.play(Create(units), run_time=1.96)

        # t=44.34: change the y scale
        self.wait(0.54)
        s_ax = make_axes(1.35)
        self.play(
            Transform(ax, s_ax),
            Transform(names, VGroup(*axis_names(s_ax))),
            Transform(line, make_line(s_ax)),
            Transform(arc, make_arc(s_ax)),
            Transform(phi, make_phi(s_ax, r"\varphi'")),
            Transform(units, make_units(s_ax)),
            FadeOut(run_leg), FadeOut(rise_leg), FadeOut(dx), FadeOut(dy),
            run_time=2.60,
        )

        # t=46.94
        self.play(Transform(caption, cap(r"Same $\Delta y/\Delta x$, different angle!", WRONG)),
                  run_time=2.52)

        # t=50.32
        self.wait(0.86)
        r_ax = make_axes()
        self.play(
            Transform(ax, r_ax),
            Transform(names, VGroup(*axis_names(r_ax))),
            Transform(line, make_line(r_ax)),
            Transform(arc, make_arc(r_ax)),
            Transform(phi, make_phi(r_ax, r"\varphi'")),
            Transform(units, make_units(r_ax)),
            run_time=3.88,
        )

        # t=54.20
        self.play(Transform(phi, make_phi(r_ax, r"\varphi")),
                  Transform(caption, cap("Same unit on both axes", OBJ2)), run_time=3.90)

        # t=58.10
        self.play(Indicate(slope_line, color=OBJ2, scale_factor=1.12), run_time=2.56)

        # t=61.26
        self.wait(0.60)
        ratio = formula(r"m = \dfrac{\Delta y}{\Delta x}", color=OBJ1, size=F_MAIN)
        ratio.move_to([COL, -0.5, 0])
        self.play(Write(ratio),
                  slope_line.animate.set_opacity(0.4),
                  box.animate.set_stroke(opacity=0.4),
                  FadeOut(units),
                  run_time=3.64)

        # t=64.90
        inv = body("Scale-invariant", OBJ1, F_LABEL).next_to(ratio, DOWN, buff=0.3)
        self.play(Write(inv), run_time=2.42)

        # t=68.02
        self.wait(0.70)
        self.play(Transform(caption, cap(r"But $\tan\varphi$ unlocks trigonometry...")),
                  slope_line.animate.set_opacity(1), box.animate.set_stroke(opacity=1),
                  run_time=3.98)

        # t=72.00
        self.play(Indicate(caption, color=BUILD, scale_factor=1.08), run_time=3.32)

        # t=75.32
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=1.36)
