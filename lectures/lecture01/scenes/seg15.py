"""
Sequence 15 -- "Transition to lines" (transition/motivation).
Source: lecture1_audio.mp3, interval [1038.10s, 1108.18s] (target duration
70.08s; actual cut duration 70.10s, see manim/lecture1_seg15_audio.mp3).
Timestamps: faster-whisper word-level timestamps,
lecture1_whisper_timestamps.json (same file as sequences 1-14).

Start bound (1038.10s) = start of "Now, if we look at any textbook in
which we deal with graphs, it always seems that we start with graphs of
straight lines." This is the first sentence after sequence 14's closing
remark, which ends at 1037.30s ("...why we want to study pictures rather
than functions."), per lecture1_seg14.py.

End bound (1108.18s) = end of "...notice again then that the straight
line is an important building block." This closes the "why straight
lines / tangent approximation" discussion (Sec 49-50 per
lecture1_analysis_english.md item 15). The very next sentence (1108.74s,
"By the way, again, we use straight lines in a rather subtle way in
something called interpolation.") is the explicit verbal pivot into
sequence 16 (logarithmic interpolation, Sec 51-56, Board 3 "Interpolation"
panel, log 2 = 0.301, log 4 = 0.602), so it is deliberately excluded here.

Board reference (lecture1_photos.pdf, page 2, top-left board, right-hand
panel -- same board as sequences 13-14, "S = {(x,y): x^2+y^2=25}" panel is
to its left). The panel actually reads "Why Straight lines?" and shows:
axes (labeled y, x), a short curved arc in the first quadrant, a point on
the arc labeled "p", and a straight line drawn through/tangent to the arc
at that point extending further than the arc itself. This is reproduced
faithfully below (curve, point p, tangent line through p). No angle
"theta" label is legible on the photographed board itself in the crop
inspected (only "Why Straight lines?", the axes, the curve, the point p,
and the tangent line are legible); lecture1_analysis_english.md item 15
mentions "angle theta" as part of this board panel, and the professor
never names an angle explicitly in this segment's transcript excerpt
(Sec 49-50 covers only the curve/tangent/approximation narrative, the
angle "phi" for slope is introduced later, Sec 65-66, Board 5). To avoid
inventing notation not attested by the audio of *this* segment, no
"theta" label is drawn here; only what is both legible on the board photo
and spoken in this segment's transcript (curve, point p, tangent line)
is animated. This is flagged as an ambiguity (see report).

Timing correspondence table (t_local = t_absolute - 1038.10):

start_abs | end_abs | local_start | local_end | spoken cue (verbatim whisper) | visual action
1038.10 | 1040.86 | 0.00  | 2.76  | "Now, if we look at any textbook in which we deal with graphs,"            | Write title "Why Straight lines?"
1040.86 | 1045.12 | 2.76  | 7.02  | "it always seems that we start with graphs of straight lines."            | Draw axes (y, x)
1045.62 | 1048.20 | 7.52  | 10.10 | "The question is, what is so great about a straight line?"                | hold on axes (pose question, no new object)
1048.38 | 1052.28 | 10.28 | 14.18 | "After all, our pictures in general are going to be much more complicated than that." | Create the curved arc (a "complicated" curve) in the first quadrant
1052.58 | 1055.80 | 14.48 | 17.70 | "What advantages there in starting with straight lines?"                  | hold on curve
1056.22 | 1064.44 | 18.12 | 26.34 | "And again, we begin to realize how straight lines are the backbone of all types of analytical procedures and all types of curve plotting." | Write caption "straight lines: the backbone of curve plotting"
1064.84 | 1074.32 | 26.74 | 36.22 | "For example, let's suppose we were studying this particular curve, and we wanted to know what was happening to that curve in a neighborhood around the point p." | Mark point p on the curve (Dot + label "p")
1075.24 | 1078.50 | 37.14 | 40.40 | "Let's draw in the tangent line to the curve at the point p."             | Create the tangent line through p
1079.18 | 1088.90 | 41.08 | 50.80 | "Notice that this line that we've drawn serves as a wonderful approximation curve itself if we stay close enough to the point of tangency." | Indicate the tangent line + write "local approximation" label
1089.46 | 1097.70 | 51.36 | 59.60 | "In other words, notice how much we can deduce about this curve if we study only the straight line segment, the point of tangency." | Highlight the short segment of curve near p together with the tangent (Indicate both)
1097.70 | 1101.84 | 59.60 | 63.74 | "Of course, the approximation gets worse and worse as we move further and further out." | Extend the curve further (fade in an extra loop away from p) to show divergence from the tangent
1102.22 | 1108.18 | 64.12 | 70.08 | "But in a neighborhood of the point of what's going on, notice again then that the straight line is an important building block." | Hold, then FadeOut everything (closing beat, transition to sequence 16)
"""

from manim import *
import numpy as np
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "assets"))
from charte import *


class Lecture1Seg15(Scene):
    def at(self, t):
        """Wait until local time t (seconds from the segment start)."""
        if t - self.renderer.time > 1 / 60:
            self.wait(t - self.renderer.time)

    def construct(self):
        heading = title("Why straight lines?")
        self.play(Write(heading), run_time=2.76)

        ax = axes([-0.5, 5, 1], [-0.5, 3, 1], 7.0, 4.2).move_to([0, -0.65, 0])
        names = VGroup(*axis_names(ax))
        self.play(Create(ax), FadeIn(names), run_time=4.26)

        def f(t):
            return 0.15 * t**2 + 0.3 * np.sin(1.6 * t) + 0.4

        def curve_func(t):
            return ax.c2p(t, f(t))

        self.at(10.28)
        curve = ParametricFunction(curve_func, t_range=[0.3, 3.6], color=INK, stroke_width=W_CURVE)
        self.play(Create(curve), run_time=3.90)

        self.at(18.12)
        backbone = body("Straight lines: the backbone of curve plotting", color=MUTED)
        backbone.move_to(UP * 2.5)
        self.play(Write(backbone), run_time=8.22)

        self.at(26.74)
        tp = 2.1
        slope = 0.3 * tp + 0.48 * np.cos(1.6 * tp)

        def tan(t):
            return f(tp) + slope * (t - tp)

        p_dot = point(curve_func(tp))
        p_label = formula("p", color=OBJ1).next_to(p_dot, UP, buff=0.18)
        self.play(FadeIn(p_dot), Write(p_label), run_time=9.48)

        self.at(37.14)
        tangent = Line(ax.c2p(0.7, tan(0.7)), ax.c2p(3.6, tan(3.6)), color=BUILD, stroke_width=W_CURVE)
        self.play(Create(tangent), run_time=3.26)
        self.add(p_dot)

        self.at(41.08)
        approx = body("Local approximation", color=BUILD, size=F_LABEL).move_to(ax.c2p(3.0, 0.55))
        self.play(Indicate(tangent, color=BUILD, scale_factor=1.05), Write(approx), run_time=9.72)

        self.at(51.36)
        near = ParametricFunction(curve_func, t_range=[tp - 0.35, tp + 0.35], color=OBJ1, stroke_width=7)
        self.play(Create(near), Indicate(tangent, color=BUILD, scale_factor=1.03), run_time=8.24)
        self.add(p_dot)

        # t=59.60: gap between curve and tangent far from p, with the mention beside it
        t_far = 3.5
        gap = guide(ax.c2p(t_far, tan(t_far)), ax.c2p(t_far, f(t_far)), color=WRONG)
        note = body(r"Approximation worsens\\further from $p$", color=WRONG)
        note.next_to(gap, RIGHT, buff=0.3)
        self.play(Create(gap), Write(note), run_time=2.5)

        self.at(66.12)
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=70.083 - 66.12)
