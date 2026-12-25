"""
Sequence 22 -- "Complete worked example" (worked example).
Source: lecture1_audio.mp3, interval [1838.22s, 1979.34s]
(target duration 141.12s; actual cut duration verified against
manim/lecture1_seg22_audio.mp3 = 00:02:21.12 = 141.12s, deviation 0.00s).
Timestamps: faster-whisper word-level timestamps,
lecture1_whisper_timestamps.json (same file as sequences 1-21).

Start bound (1838.22s) = start of "Let's illustrate this thing with a
specific example." -- the explicit verbal pivot into sequence 22,
immediately following sequence 21's closing beat "... until you get
used to them.", which ended at 1837.94s (excluded from seg21 per its
own docstring).

End bound (1979.34s) = end of "... but notice that we can even see
algebraically that 8 comma 12 must be below the line." -- the closing
beat of the worked example (membership test + "below the line"
geometric interpretation), matching the scope given for sequence 22
(Sec 80-86). The very next sentence (1980.08s, "In other words, our
study of equations allows us not only to visualize lines as
equations, but we can also visualize inequalities as pictures.")
begins the transition toward the inequalities-as-regions / simultaneous
equations material that belongs to sequence 23 (Sec 87-93, Board 6),
so it is deliberately excluded here.

Board reference (lecture1_photos.pdf, page index 1 [0-indexed], same
page as sequences 17-21's board photos, cropped as
manim/board4_crop2.png). Decrypted with pikepdf (empty user password
opens the file) and rendered at 200 dpi with pdftoppm. The panel
headed "Example:" (right side of Board 4, next to the "Equations of
lines" / "line || to y-axis" panel used in seg20-21) shows:
"Example:", "m_l = 3", "(2,5) e l" [OCR "e" = epsilon, set membership],
"(y-5)/(x-2) = 3", boxed "y = 3x-1", then "Is (8,23) on l?", "y=3x-1",
"23 = 3(8) - 1", "(8,23)", "(8,12)". This is reproduced faithfully
below. No board content beyond this panel (e.g. the seg20-21
"Equations of lines" panel, or the Board 6 simultaneous-equations
panel used in seg23) is used here.

Timing correspondence table (t_local = t_absolute - 1838.22):

start_abs | end_abs | local_start | local_end | spoken cue (verbatim whisper) | visual action
1838.22 | 1840.52 | 0.00   | 2.30   | "Let's illustrate this thing with a specific example." | Write title "Example:"
1842.16 | 1850.24 | 3.94   | 12.02  | "Suppose I say to you, I am thinking of the line whose slope is 3 and which passes through the point 2 comma 5." | Write "m_l = 3" then "(2,5) in l"
1850.56 | 1859.86 | 12.34  | 21.64  | "And notice the language of sets here. To say that 2 comma 5 is on the line is the same as saying that 2 comma 5 belongs to the set of points determined by the line." | Indicate the "in l" set-membership notation
1860.36 | 1876.70 | 22.14  | 38.48  | "Drawing a rough sketch over here ... 2 comma 5 is still 2 and 5, no matter how I draw the picture." | Create axes + line l (not to scale) + point (2,5) with label
1877.26 | 1882.88 | 39.04  | 44.66  | "So for example, if I say, OK, let's see what it means for the point x comma y to belong here." | FadeIn variable point (x,y) on the line
1883.42 | 1893.62 | 45.20  | 55.40  | "I say, well, what does that mean? My slope is going to have to be what? y minus 5, that's my rise. My run is x minus 2, and that must equal 3." | Write "(y-5)/(x-2) = 3"
1894.80 | 1904.96 | 56.58  | 66.74  | "And if I clear this of fractions, I get what? y is equal to 3x minus 1." | Write + box "y = 3x - 1"
1907.43 | 1914.49 | 69.21  | 76.27  | "By the way, let's check out if x is 2, 2 times 3 is 6 minus 1 is 5, 2 comma 5 is on the line." | Indicate point (2,5) on the drawn line (verification)
1914.91 | 1924.27 | 76.69  | 86.05  | "You see, here's the thing. We talked about the line geometrically. Now I have an algebraic equation. I no longer have to refer to the picture. I have something analytic now." | Indicate boxed equation (analytic vs geometric)
1924.71 | 1930.31 | 86.49  | 92.09  | "For example, suppose a person says to me, I wonder if the point 8 comma 23 is on this line." | Write "Is (8,23) on l?"
1930.71 | 1938.09 | 92.49  | 99.87  | "I don't have to draw a picture to scale. I don't have to waste any time. I know that the equation of my line is y equals 3x minus 1." | Write "y = 3x - 1" restated next to the question
1938.57 | 1946.75 | 100.35 | 108.53 | "By the way, if y equals 3x minus 1, as soon as x is 8, as soon as x is 8, what must y equal?" | Write substitution "3(8) - 1"
1947.53 | 1960.58 | 109.31 | 122.36 | "y must equal 23, is that right? And so is the point 8 comma 23 on the line?" | Write "23 = 3(8) - 1", plot point (8,23) on the line
1961.74 | 1962.28 | 123.52 | 124.06 | "Yes." | Checkmark on (8,23)
1962.86 | 1964.10 | 124.64 | 125.88 | "How about 8 comma 12?" | Write "(8,12)"
1965.96 | 1979.34 | 127.74 | 141.12 | "8 comma 12 isn't on the line because 3 times 8 minus 1 is not 12, but notice that we can even see algebraically that 8 comma 12 must be below the line." | Write "3(8)-1=23 != 12", plot point (8,12) below the line, geometric "below the line" annotation

Revision (style charter + user requests): see assets/charte_graphique.md;
where the table above differs, the code prevails.
"""

from manim import *
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "assets"))
from charte import *


class Lecture1Seg22(Scene):
    def at(self, t):
        """Wait until local time t (seconds)."""
        d = t - self.renderer.time
        if d > 1 / 60:
            self.wait(d)

    def construct(self):
        head = title("Example")
        self.play(Write(head), run_time=2.3)

        X = 3.2  # right column
        m_label = formula(r"m_{\ell} = 3").move_to([X, 2.2, 0])
        point_in_l = formula(r"(2,5) \in \ell").move_to([X, 1.35, 0])
        self.at(3.94)
        self.play(Write(m_label), run_time=3.5)
        self.play(Write(point_in_l), run_time=4.58)

        self.at(12.34)  # "notice the language of sets"
        self.play(Indicate(point_in_l, color=OBJ1, scale_factor=1.2), run_time=9.30)

        # Graph to scale: every point is placed with c2p.
        ax = axes([-1, 10, 1], [-5, 30, 5], 4.9, 5.0).move_to([-2.9, -0.45, 0])
        names = VGroup(*axis_names(ax))
        line_l = Line(ax.c2p(0, -1), ax.c2p(9, 26), color=INK, stroke_width=W_CURVE)
        line_label = formula(r"\ell", size=F_BODY).next_to(line_l.get_end(), RIGHT, buff=0.15)
        dot25 = point(ax.c2p(2, 5), OBJ1)
        label25 = formula("(2,5)", color=OBJ1, size=F_LABEL).next_to(dot25, RIGHT, buff=0.12)

        self.at(22.14)  # "Drawing a rough sketch over here"
        self.play(Create(ax), Write(names), run_time=5.4)
        self.play(Create(line_l), Write(line_label), FadeIn(dot25), Write(label25), run_time=10.94)

        dot_xy = point(ax.c2p(5.5, 15.5), BUILD)
        label_xy = formula("(x,y)", color=BUILD, size=F_LABEL).next_to(dot_xy, LEFT, buff=0.12)
        self.at(39.04)
        self.play(FadeIn(dot_xy, scale=1.5), Write(label_xy), run_time=5.62)

        derivation = formula(r"\frac{y - 5}{x - 2} = 3").move_to([X, 0.25, 0])
        self.at(45.20)
        self.play(Write(derivation), run_time=10.20)

        eq = formula("y = 3x - 1", size=F_MAIN).move_to([X, -1.15, 0])
        self.at(56.58)
        self.play(Write(eq), run_time=8.16)
        frame = boxed(eq)
        self.play(Create(frame), run_time=2.0)

        self.at(69.21)  # check (2,5)
        self.play(Indicate(VGroup(dot25, label25), color=OBJ1, scale_factor=1.4), run_time=7.06)

        self.at(76.69)  # "Now I have an algebraic equation"
        self.play(Indicate(VGroup(eq, frame), color=GOLD_T, scale_factor=1.15), run_time=9.36)

        # "For example ... is (8,23) on this line?" : clear what is done with
        self.at(86.49)
        result = VGroup(eq, frame)
        self.play(FadeOut(m_label, point_in_l, derivation, dot_xy, label_xy), run_time=0.5)
        self.play(result.animate.move_to([X, 2.0, 0]), run_time=0.8)
        question = formula(r"\text{Is } (8,23) \text{ on } \ell\text{?}").move_to([X, 0.9, 0])
        self.play(Write(question), run_time=4.3)

        self.at(95.81)  # "I know that the equation of my line is y = 3x - 1"
        self.play(Indicate(result, color=GOLD_T, scale_factor=1.12), run_time=4.0)

        self.at(100.35)  # "as soon as x is 8, what must y equal?"
        guide8 = guide(ax.c2p(8, 0), ax.c2p(8, 23))
        x8 = formula("x = 8", color=MUTED, size=F_LABEL).next_to(ax.c2p(8, 0), DOWN, buff=0.15)
        self.play(Create(guide8), FadeIn(x8), run_time=8.18)

        y23 = formula("y = 23", color=OBJ2).move_to([X, 0.1, 0])
        self.at(109.31)  # "y must equal 23"
        self.play(Write(y23), run_time=6.0)
        dot823 = point(ax.c2p(8, 23), OBJ2)
        label823 = formula("(8,23)", color=OBJ2, size=F_LABEL).next_to(dot823, LEFT, buff=0.12)
        self.play(FadeIn(dot823, scale=1.5), Write(label823), run_time=7.05)

        check = formula(r"\checkmark", color=OBJ2).next_to(label823, LEFT, buff=0.15)
        self.at(123.52)  # "Yes."
        self.play(FadeIn(check, scale=1.5), run_time=0.54)

        point812 = formula("(8,12)", color=WRONG).move_to([X, -0.8, 0])
        self.at(124.64)
        self.play(Write(point812), run_time=1.24)

        not_equal = formula(r"3(8) - 1 = 23 \neq 12", color=WRONG).move_to([X, -1.6, 0])
        dot812 = point(ax.c2p(8, 12), WRONG)
        label812 = formula("(8,12)", color=WRONG, size=F_LABEL).next_to(dot812, RIGHT, buff=0.12)
        below_text = body("(8,12) is below the line", color=WRONG).move_to([X, -2.45, 0])
        self.at(127.74)
        self.play(Write(not_equal), run_time=5.0)
        self.play(FadeIn(dot812, scale=1.5), Write(label812), run_time=4.5)
        self.play(Write(below_text), run_time=3.88)
        self.at(141.083)
