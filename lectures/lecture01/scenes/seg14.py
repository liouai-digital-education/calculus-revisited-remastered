"""
Sequence 14 -- "Inequalities <-> inside/outside the circle" (generalization).
Source: lecture1_audio.mp3, interval [935.61s, 1037.30s] (target duration
101.69s; actual cut duration 101.69s, see manim/lecture1_seg14_audio.mp3).
Timestamps: faster-whisper word-level timestamps,
lecture1_whisper_timestamps.json (same file as sequences 1-13).

Start bound (935.61s) = start of "On the other hand, watch what our picture
seems to give us that we didn't have before." This is the exact end of
sequence 13 (see lecture1_seg13.py, which ends at 935.07s); the words
935.07->935.61 are a short silent/breath gap between segments.

End bound (1037.30s) = end of "...why we want to study pictures rather than
functions." This closing remark ("Well, this then shows us why we want to
study pictures rather than functions.") wraps up the inside/outside-the-
circle generalization (Sec 44-48). The very next words (1038.10s, "Now, if
we look at any textbook in which we deal with graphs, it always seems that
we start with graphs of straight lines.") open sequence 15 ("Why start with
straight lines?", Sec 49-50), a clear topic shift to lines/tangent, per
lecture1_analysis_english.md item 14 vs. item 15.

Board reference (lecture1_photos.pdf, Board 3, top-left panel -- same board
as sequence 13): the annotation "inside the circle" next to the point
(1,2), which was deliberately left un-animated in seg13's header comment,
is animated here, together with the inequality classification
x^2+y^2 < 25 / > 25 / = 25 that the professor derives orally in this
segment (no such inequalities are written on the board photo itself beyond
the "inside the circle" label; the < / > / = 25 forms are stated only in
speech in Sec 44-48, so they are reconstructed here as spoken content, not
invented notation -- they are the direct algebraic paraphrase of "inside"/
"outside"/"on the circle" that the professor gives verbatim: "the set of
all points for which x squared plus y squared is less than 25" / "outside
that circle, x squared plus y squared is greater than 25" / "on the
circle, x squared plus y squared equals 25").

This scene is self-contained: it redraws a minimal circle + axes + the
point (1,2), rather than assuming the viewer has just watched sequence 13.

Timing correspondence table (t_local = t_absolute - 935.61):

start_abs | end_abs | local_start | local_end | spoken cue (verbatim whisper) | visual action
935.61 | 940.41 | 0.00  | 4.80  | "On the other hand, watch what our picture seems to give us that we didn't have before." | Write title "What does the picture give us?" ; draw axes + circle (radius 5, scaled) reused setup
940.83 | 945.15 | 5.22  | 9.54  | "Let's return to our point 1 comma 2, which we saw didn't belong to S."          | FadeIn point (1,2) marked outside... actually inside; place Dot at (1,2) with label "(1,2)"; recall "(1,2) not in S" caption
945.83 | 948.25 | 10.22 | 12.64 | "Well, look at this. Where would 1 comma 2 be?"                                  | Indicate the dot (question pose)
948.81 | 952.11 | 13.20 | 16.50 | "1 comma 2 would be inside the circle."                                          | Write label "inside the circle" next to the dot (the board annotation)
952.53 | 964.54 | 16.92 | 28.93 | "Why is that? Because you see, if we take the point 1 comma 2... notice that the" | Draw a segment from origin to (1,2) (distance segment), hold
964.54 | 968.94 | 28.93 | 33.33 | "distance from the origin to the point 1 comma 2 is less than 5."                | Write "distance < 5" next to the segment
969.04 | 974.24 | 33.43 | 38.63 | "the distance is less than 5, so the square of the distance is less than 25."    | Transform "distance < 5" -> "(distance)^2 < 25"
974.62 | 982.42 | 39.01 | 46.81 | "not only can we say that 1 comma 2 does not belong to S... we can now say what?" | hold on the inequality; small recall caption "(1,2) not in S" fades slightly
984.04 | 990.78 | 48.43 | 55.17 | "1 comma 2 is, and notice the geometric language here, is inside the circle."    | Write "(1,2) is INSIDE the circle" (geometric phrasing emphasized)
994.54 | 1005.18 | 58.93 | 69.57 | "the study of inequalities can now be reduced ... talk about such things as inside and outside." | Write caption "inequalities <-> inside / outside"
1006.10 | 1009.92 | 70.49 | 74.31 | "inside the circle, which is a simple geometric concept, just means what?"       | Indicate "inside" keyword
1010.30 | 1014.32 | 74.69 | 78.71 | "The set of all points for which x squared plus y squared is less than 25."      | Write "inside: x^2+y^2 < 25"
1014.80 | 1019.18 | 79.19 | 83.57 | "Outside that circle, x squared plus y squared is greater than 25."              | Write "outside: x^2+y^2 > 25"
1019.54 | 1023.36 | 83.93 | 87.75 | "On the circle, x squared plus y squared equals 25."                             | Write "on the circle: x^2+y^2 = 25"
1024.00 | 1031.16 | 88.39 | 95.55 | "Again, a nice identification between numbers and pictures, analysis and geometry." | Indicate the three-line classification (algebra <-> geometry) box
1031.96 | 1037.30 | 96.35 | 101.69 | "Well, this then shows us why we want to study pictures rather than functions." | Hold, then FadeOut everything (closing beat, transition to sequence 15)
"""

from manim import *
import numpy as np
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "assets"))
from charte import *


class Lecture1Seg14(Scene):
    def at(self, t):
        """Wait until local time t (seconds from the segment start)."""
        if t - self.renderer.time > 1 / 60:
            self.wait(t - self.renderer.time)

    def construct(self):
        heading = title("What does the picture give us?")
        self.play(Write(heading), run_time=2.4)

        ax = axes([-6, 6, 1], [-6, 6, 1], 3.8, 3.8).move_to([-3.2, 0.35, 0])
        origin = ax.c2p(0, 0)
        radius = ax.c2p(5, 0)[0] - origin[0]
        circle = Circle(radius=radius, color=INK, stroke_width=W_CURVE).move_to(origin)
        names = VGroup(*axis_names(ax))
        self.play(Create(ax), FadeIn(names), Create(circle), run_time=2.4)

        self.at(5.22)
        p = ax.c2p(1, 2)
        dot = point(p)
        dot_label = formula("(1,2)", color=OBJ1, size=F_LABEL).next_to(dot, UR, buff=0.06)
        cx = 3.0
        recall = formula(r"(1,2)\notin S", color=MUTED).move_to([cx, 2.15, 0])
        self.play(FadeIn(dot), Write(dot_label), Write(recall), run_time=4.32)

        self.at(10.22)
        self.play(Indicate(dot, color=BUILD, scale_factor=1.8), run_time=2.42)

        self.at(13.20)
        inside_label = body("Inside the circle", color=OBJ1).move_to([-3.2, -1.9, 0])
        self.play(Write(inside_label), run_time=3.30)

        self.at(16.92)
        segment = Line(origin, p, color=BUILD, stroke_width=W_CURVE)
        self.play(Create(segment), run_time=12.01)
        self.add(dot)

        # "distance < 5" under "Inside the circle"
        self.at(28.93)
        distance = formula(r"\text{distance} < 5", color=BUILD).next_to(inside_label, DOWN, buff=0.28)
        self.play(Write(distance), run_time=4.40)

        self.at(33.43)
        distance_sq = formula(r"(\text{distance})^2 < 25", color=BUILD).move_to(distance)
        self.play(Transform(distance, distance_sq), run_time=5.20)

        self.at(39.01)
        self.play(Indicate(recall, color=BUILD, scale_factor=1.1), run_time=7.80)

        self.at(48.43)
        phrase = body("$(1,2)$ is inside the circle", color=OBJ1).move_to([cx, 1.35, 0])
        self.play(Write(phrase), run_time=6.74)

        self.at(58.93)
        reduction = body(r"Inequalities $\leftrightarrow$ inside / outside").move_to([cx, 0.4, 0])
        self.play(Write(reduction), run_time=10.64)

        self.at(70.49)
        self.play(Indicate(inside_label, color=BUILD, scale_factor=1.1), run_time=3.82)

        self.at(74.69)
        inside = formula(r"\text{Inside: } x^2+y^2 < 25", color=OBJ1)
        outside = formula(r"\text{Outside: } x^2+y^2 > 25", color=WRONG)
        on = formula(r"\text{On the circle: } x^2+y^2 = 25")
        table = VGroup(inside, outside, on).arrange(DOWN, buff=0.35, aligned_edge=LEFT)
        table.move_to([cx, -1.4, 0])
        self.play(Write(inside), run_time=4.02)
        self.at(79.19)
        self.play(Write(outside), run_time=4.38)
        self.at(83.93)
        self.play(Write(on), run_time=3.82)

        self.at(88.39)
        self.play(Create(boxed(table)), run_time=1.5)

        self.at(95.54)
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=101.567 - 95.54)
