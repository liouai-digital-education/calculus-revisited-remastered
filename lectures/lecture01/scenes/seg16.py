"""
Sequence 16 -- "Logarithmic interpolation" (worked example, caveat on
linear approximation).
Source: lecture1_audio.mp3, interval [1108.74s, 1281.86s] (target
duration 173.12s; actual cut duration verified against
manim/lecture1_seg16_audio.mp3).
Timestamps: faster-whisper word/segment-level timestamps,
lecture1_whisper_timestamps.json (same file as sequences 1-15).

Start bound (1108.74s) = start of "By the way, again, we use straight
lines in a rather subtle way in something called interpolation." This
is the explicit verbal pivot excluded from the end of sequence 15 (see
lecture1_seg15.py docstring), which closed at 1108.18s.

End bound (1281.86s) = end of "Well, enough about that." This is the
closing filler that ends the interpolation discussion (Sec 51-56 per
lecture1_analysis_english.md item 16). The very next sentence (1282.42s,
"Once we've talked about why straight lines are important, the next
thing is how do we measure straight lines?") is the explicit verbal
pivot into sequence 17 (analytic definition of slope, Sec 57-64, Board 5
"slope:" panel), so -- following the same convention used at the
sequence 15/16 boundary -- it is deliberately excluded here and left for
sequence 17.

Board reference (lecture1_photos.pdf, page 2 [0-indexed page 1], top-left
board, right-hand panel, "Interpolation" -- same board as sequence 15's
"Why Straight lines?" panel, immediately below/right of it). Inspected at
high resolution (crop + 1200dpi render). The panel actually reads:
  "Interpolation:"
  "log 2 = 0.301"
  "log 4 = 0.602"
  an arrow pointing to "0.477" (with a partially erased/ghosted line
  above it, illegible, presumably an intermediate erased "log 3 = ..."
  attempt)
  a small sketched graph: axes, a curve rising and concave up, three
  points marked at x = 2, 3, 4 on the curve (small circles), a straight
  secant-like line drawn through the x=2 and x=4 points, and vertical
  drop lines from the x=2, 3, 4 points down to the x-axis (illustrating
  the "heights" log 2, log 3, log 4 read off the curve).
CONFIRMED: the interpolated guess "0.452" is NOT written anywhere on
the physical board -- it is spoken only (the professor says "about,
what, 4, 5, 2" at 1147.56-1151.8s and "I don't find point 452" at
1157.08-1161.38s, and again "That was the 0.452" at 1253.06-1254.78s).
Only log2=0.301, log4=0.602, and 0.477 are attested on the board itself.
In this scene, 0.452 is therefore drawn in a visually distinct style
(dashed guide line, smaller/lighter label marked "(computed, not on
board)") to keep the board-vs-spoken distinction explicit, while still
faithfully depicting the number since it is genuinely spoken content
central to the pedagogical point.

The curve itself (log10) is reconstructed as the real mathematical
base-10 logarithm, not invented: log10(2)=0.301, log10(4)=0.602 and
log10(3)=0.4771 match the spoken/written values exactly, and the curve
is genuinely concave (down, i.e. concave as a function -- second
derivative negative), which reproduces exactly the "secant below curve"
geometric argument stated in the audio (1241.42-1248.42s) and sketched
on the board.

Timing correspondence table (t_local = t_absolute - 1108.74):

start_abs | end_abs  | local_start | local_end | spoken cue (verbatim whisper) | visual action
1108.74 | 1114.80 | 0.00   | 6.06   | "By the way, again, we use straight lines in a rather subtle way in something called interpolation." | Write title "Interpolation"
1115.50 | 1119.28 | 6.76   | 10.54  | "For example, let's suppose I go to a log table, and I look up the log of 2."          | Create axes + log curve (faint) + mark x=2 on axis
1119.86 | 1122.76 | 11.12  | 14.02  | "I find that the log of 2 is point 301."                                              | Plot point A=(2,0.301) + label "log 2 = 0.301"
1123.94 | 1125.32 | 15.20  | 16.58  | "I look up the log of 4."                                                             | mark x=4 on axis
1125.32 | 1128.06 | 16.58  | 19.32  | "I find that's point 602."                                                            | Plot point B=(4,0.602) + label "log 4 = 0.602"
1128.72 | 1132.76 | 19.98  | 24.02  | "Now I look for the log of 3, and I see it's been obliterated."                       | Mark x=3 on axis with "?" placeholder
1133.60 | 1136.20 | 24.86  | 27.46  | "I don't know what it is, so I say, well, let me guess."                              | hold on "?"
1137.46 | 1146.86 | 28.72  | 38.12  | "3 is halfway between 2 and 4. Therefore ... halfway between the log of 2 and the log of 4." | Create secant line A-B
1147.56 | 1152.68 | 38.82  | 43.94  | "And so halfway between here would be about, what, 4, 5, 2, roughly speaking."        | Dashed vertical at x=3 up to secant + label "0.452 (guess, computed, not on board)"
1153.42 | 1161.38 | 44.68  | 52.64  | "All of a sudden, the obliteration ... I don't find point 452."                        | Indicate "?" turning into a question (hold, slight shake)
1161.76 | 1171.66 | 53.02  | 62.92  | "Instead, I find, well, let's write it over here. What I find is 0.477."              | Reveal point C=(3,0.477) above the secant + label "0.477"
1172.70 | 1192.58 | 63.96  | 83.84  | "this is a pretty big error ... interpolation hinges on replacing a curve by a straight line approximation." | Write caption "interpolation = curve replaced by a straight line"
1193.28 | 1200.82 | 84.54  | 92.08  | "if we were to draw the curve of the logarithm function ... picture is something like this." | Create the real log curve through A, C, B (fixes the "picture")
1201.50 | 1213.22 | 92.76  | 104.48 | "when we looked up the log of 2 ... log of 4, this height is what we would have found." | Draw dashed vertical guide lines at x=2 and x=4 up to the curve
1215.42 | 1222.96 | 106.68 | 114.22 | "If we had looked up ... log of 3, this is the height ... that's 0.477."              | Draw dashed vertical guide at x=3 up to the curve, re-Indicate label "0.477"
1223.46 | 1231.28 | 114.72 | 122.54 | "Notice ... if we go halfway from here to here, we do not go halfway ... depends on the shape of the curve." | Indicate curve (concavity emphasis)
1231.72 | 1239.14 | 122.98 | 130.40 | "The only time you can be sure ... proportional parts is if the curve ... was a straight line." | hold
1241.42 | 1248.42 | 132.68 | 139.68 | "notice, by the way, that by the shape of this curve, the straight line falls below the curve." | Highlight secant (color change) below curve, shade the gap region
1248.66 | 1254.78 | 139.92 | 146.04 | "the height that we found was to the straight line, not to the curve. That was the 0.452." | Re-Indicate the 0.452 label on the secant
1255.82 | 1263.52 | 147.08 | 154.78 | "we got a smaller than the right answer because we approximated as if it was a straight line." | Draw a double-arrow between the 0.452 point and the 0.477 point (the error gap)
1263.92 | 1279.68 | 155.18 | 170.94 | "interpolation hinges on ... the straight line approximation to the curve is sufficiently accurate." | Write closing caption "valid only if the interval is small"
1280.72 | 1281.86 | 171.98 | 173.12 | "Well, enough about that."                                                            | FadeOut everything (closing beat, transition to sequence 17)
"""

from manim import *
import numpy as np
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "assets"))
from charte import *


class Lecture1Seg16(Scene):
    def at(self, t):
        """Wait until local time t (seconds from the segment start)."""
        if t - self.renderer.time > 1 / 60:
            self.wait(t - self.renderer.time)

    def construct(self):
        heading = title("Interpolation")
        self.play(Write(heading), run_time=6.06)

        self.at(6.76)
        ax = axes([0, 5, 1], [0, 0.8, 0.2], 8.0, 4.4).move_to([-0.2, -0.4, 0])
        names = VGroup(*axis_names(ax))

        def x_number(x):
            return formula(str(x), color=MUTED, size=F_LABEL).next_to(ax.c2p(x, 0), DOWN, buff=0.15)

        y_numbers = VGroup(*[
            formula(f"{v}", color=MUTED, size=F_LABEL).next_to(ax.c2p(0, v), LEFT, buff=0.15)
            for v in (0.2, 0.4, 0.6)
        ])
        curve = ax.plot(np.log10, x_range=[1.0, 4.85], color=INK, stroke_width=W_CURVE)
        self.play(Create(ax), FadeIn(names), FadeIn(y_numbers), Create(curve),
                  Write(x_number(2)), run_time=3.78)

        y2, y3, y4 = np.log10(2), np.log10(3), np.log10(4)

        self.at(11.12)
        A = point(ax.c2p(2, y2))
        A_label = formula(r"\log 2 = 0.301", color=OBJ1).next_to(A, UL, buff=0.12)
        self.play(FadeIn(A), Write(A_label), run_time=2.90)

        self.at(15.20)
        self.play(Write(x_number(4)), run_time=1.38)
        B = point(ax.c2p(4, y4))
        B_label = formula(r"\log 4 = 0.602", color=OBJ1).next_to(B, UL, buff=0.12)
        self.play(FadeIn(B), Write(B_label), run_time=2.74)

        self.at(19.98)
        question = formula("?", color=MUTED, size=F_MAIN).move_to(ax.c2p(3, 0.4))
        self.play(Write(x_number(3)), Write(question), run_time=4.04)

        self.at(24.86)
        self.play(Indicate(question, color=BUILD, scale_factor=1.3), run_time=2.60)

        self.at(28.72)
        secant = Line(A.get_center(), B.get_center(), color=BUILD, stroke_width=W_CURVE)
        self.play(Create(secant), run_time=9.40)
        self.add(A, B)

        self.at(38.82)
        guess_y = (y2 + y4) / 2  # 0.4515, spoken "452"
        guess_point = ax.c2p(3, guess_y)
        guess_dashed = guide(ax.c2p(3, 0), guess_point, color=BUILD)
        guess_dot = point(guess_point, color=BUILD)
        guess_label = body(r"0.452\\(guess)", color=BUILD, size=F_LABEL).move_to(ax.c2p(3.5, 0.40))
        self.play(FadeOut(question), Create(guess_dashed), FadeIn(guess_dot),
                  Write(guess_label), run_time=5.12)

        self.at(44.68)
        self.play(Indicate(guess_dot, color=WRONG, scale_factor=1.5), run_time=7.96)

        self.at(53.02)
        C = point(ax.c2p(3, y3), color=OBJ2)
        C_label = formula("0.477", color=OBJ2).move_to(ax.c2p(2.7, 0.54))
        self.play(FadeIn(C), Write(C_label), run_time=9.90)

        self.at(63.96)
        caption1 = body("Interpolation: the curve is replaced by a straight line").move_to(UP * 2.55)
        self.play(Write(caption1), run_time=19.88)

        self.at(84.54)
        self.play(Indicate(curve, color=BUILD, scale_factor=1.02), run_time=7.54)
        self.add(secant, A, B, C, guess_dot)

        self.at(92.76)
        guide2 = guide(ax.c2p(2, 0), ax.c2p(2, y2), color=OBJ1)
        guide4 = guide(ax.c2p(4, 0), ax.c2p(4, y4), color=OBJ1)
        self.play(Create(guide2), Create(guide4), run_time=11.72)

        self.at(106.68)
        guide3b = guide(ax.c2p(3, 0), ax.c2p(3, y3), color=OBJ2)
        self.play(Create(guide3b), Indicate(C_label, color=OBJ2, scale_factor=1.2), run_time=7.54)
        self.add(guess_dot, C)

        self.at(114.72)
        self.play(Indicate(curve, color=BUILD, scale_factor=1.03), run_time=7.82)
        self.add(secant, A, B, C, guess_dot)

        # t=132.68: the straight line falls below the curve (area between the two)
        self.at(132.68)
        chord = ax.plot(lambda x: y2 + (y4 - y2) * (x - 2) / 2, x_range=[2, 4])
        arc = ax.plot(np.log10, x_range=[2, 4])
        gap_region = ax.get_area(arc, x_range=[2, 4], bounded_graph=chord, color=BUILD, opacity=0.25)
        self.play(FadeIn(gap_region), Indicate(secant, color=BUILD, scale_factor=1.03), run_time=7.00)
        self.add(A, B, C, guess_dot)

        self.at(139.92)
        self.play(Indicate(guess_dot, color=WRONG, scale_factor=1.5),
                  Indicate(guess_label, color=WRONG, scale_factor=1.1), run_time=6.12)

        # t=147.08: size of the error, measured just left of x = 3
        self.at(147.08)
        x_err = 2.45
        level_true = guide(ax.c2p(x_err - 0.1, y3), ax.c2p(3, y3))
        level_guess = guide(ax.c2p(x_err - 0.1, guess_y), ax.c2p(3, guess_y))
        error_arrow = DoubleArrow(
            ax.c2p(x_err, guess_y), ax.c2p(x_err, y3), color=WRONG, buff=0,
            stroke_width=3, tip_length=0.07, max_stroke_width_to_length_ratio=30,
            max_tip_length_to_length_ratio=0.45)
        error_label = body("Error", color=WRONG, size=F_LABEL)
        error_label.next_to(error_arrow, LEFT, buff=0.25)
        self.play(Create(level_true), Create(level_guess), run_time=2.0)
        self.play(GrowFromCenter(error_arrow), FadeIn(error_label), run_time=2.0)
        self.add(C, guess_dot)

        self.at(154.68)
        self.play(FadeOut(caption1), run_time=0.5)
        caption2 = body("Valid only if the interval is small").move_to(UP * 2.55)
        self.play(Write(caption2), run_time=14.5)
        self.play(Create(boxed(caption2)), run_time=1.0)

        self.at(171.977)
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=1.14)
