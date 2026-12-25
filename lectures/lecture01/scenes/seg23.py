"""
Sequence 23 -- "Simultaneous equations <-> line intersection" (final
synthesis, derivation).
Source: lecture1_audio.mp3, interval [1980.08s, 2210.72s]
(target duration 230.64s; actual cut duration verified against
manim/lecture1_seg23_audio.wav = 00:03:50.64 = 230.64s, deviation 0.00s).
Timestamps: faster-whisper word/segment-level timestamps,
lecture1_whisper_timestamps.json (same file as sequences 1-22).

Start bound (1980.08s) = start of "In other words, our study of
equations allows us not only to visualize lines as equations, but we
can also visualize inequalities as pictures." -- the explicit pivot
away from sequence 22's line example (which ended at 1979.34s, "...
must be below the line.") into the inequalities/simultaneous-equations
material of Sec 87-93 (Board 6).

End bound (2210.72s) = end of "... The two equations could have been
different equations for the same line." -- the close of the third
case (coincident lines / infinitely many solutions) discussion. The
very next sentence (2211.28s, "Again, this may seem a little bit
sketchy and rapid, but all we want to do is give the overview...")
begins the lecture's closing recap (Sec 94, item 24 in
lecture1_analysis_english.md: "Return to the opening thesis... "),
which is deliberately excluded here and belongs to sequence 24.

Board reference (lecture1_photos.pdf, page index 1 [0-indexed],
bottom-right panel, decrypted with pikepdf and rendered at 200 dpi
with pdftoppm; crop saved as manim/board6_crop.png). The panel shows:
"Simultaneous Equations", the braced system "y=3x-1}, y=x+1}", then
"3x-1=x+1", "2x=2", "x=1", "(1,2)" (all braced together on the left);
on the right, axes with two lines labeled "y=3x-1" and "y=x+1"
crossing at a point marked "(1,2)", vertical hatch marks between the
two lines near the intersection (the shaded/hatched region), labels
"l2" and "l1" next to the lines, and below the graph "(1,2) e l1 n
l2" [OCR epsilon/cap = "in", "intersect"] followed by the braced
inequality system "{y<x+1, y>3x-1}". This is reproduced faithfully
below: l1 = y=3x-1 (the line "as before", i.e. reused from the seg22
worked example), l2 = y=x+1 (the new line), matching the professor's
explicit naming at 2119.1-2135.32 ("if we call this line as before
L1, and if we name this L2").

The professor also gives, purely orally (no separate board captured
for it, Sec 87-88, before the "Simultaneous Equations" heading is
written), a first generic illustration of a region as an inequality:
"if this is the line y equals, say, 3x plus 1 ... these are all those
values which lie ... below the height to be on the curve" (1991.22-
2012.10s). This is reproduced as a small schematic sketch (line
y=3x+1, shaded half-plane below it) that is faded out once the
professor moves on to "Simultaneous Equations" (2027.13s). No
board photo exists for this generic aside; it is drawn schematically,
using only the equation and description the professor actually gives.

The professor also verbally walks through the three cases relating
number of solutions to the relative position of the two lines
(2179.82-2210.72s: intersecting -> one solution; parallel & distinct
-> no solution; parallel & coincident -> infinitely many/"different
equations for the same line"). No board photo captures this triple
schematic either (Sec 92-93 is oral commentary on the same Board 6
picture); it is reproduced here as a brief 3-panel schematic recap,
using only the cases and wording the professor actually states.

Timing correspondence table (t_local = t_absolute - 1980.08):

start_abs | end_abs | local_start | local_end | spoken cue (verbatim/paraphrase, whisper) | visual action
1980.08 | 1990.66 | 0.00   | 10.58  | "In other words, our study of equations allows us not only to visualize lines as equations, but we can also visualize inequalities as pictures." | Write subtitle "Lines <-> Equations, Regions <-> Inequalities"
1991.22 | 2012.10 | 11.14  | 32.02  | "In other words, if we have the equation of a line ... y equals, say, 3x plus 1 ... these are all those values which lie ... below the height to be on the curve." | Draw small schematic axes + line "y=3x+1" + shaded below-region
2012.68 | 2026.78 | 12.60(sic)/32.60 | 46.70 | "Again, not a very clear example ... but our main aim is not to draw neat pictures ... to show how analytic terms can be studied very conveniently in terms of pictures." | Indicate the schematic sketch (rough sketch acknowledged)
2027.13 | 2035.80 | 47.05  | 55.72  | "In fact, perhaps to conclude today's lesson, what we should talk about is an old algebraic concept called simultaneous equations." | FadeOut schematic sketch; Write title "Simultaneous Equations"
2036.32 | 2039.58 | 56.24  | 59.50  | "Suppose you're asked to solve this pair of equations." | Write braced system y=3x-1, y=x+1
2040.20 | 2050.78 | 60.12  | 70.70  | "...if y equals 3x minus 1, and it's also equal to x plus 1, that says that x plus 1 equals 3x minus 1." | Write "x+1 = 3x-1"
2051.08 | 2057.32 | 71.00  | 77.24  | "I now solve this thing algebraically. I get 2x equals 2, so x equals 1." | Write "2x=2" then "x=1"
2057.98 | 2066.46 | 77.90  | 86.38  | "Knowing that x equals 1, I can see that y equals 2, and I see that 1 comma 2 is my solution." | Write + box "(1,2)"
2067.94 | 2076.30 | 87.86  | 96.22  | "...1 comma 2 is the only member that belongs to both of these two solution sets." | Indicate boxed (1,2)
2077.46 | 2084.36 | 97.38  | 104.28 | "Now, again, notice how I can solve this purely analytic problem without recourse to a picture." | Indicate whole algebra block
2085.32 | 2095.14 | 105.24 | 115.06 | "...if I want to think of this thing pictorially, notice that y equals 3x minus 1 is the equation of a particular straight line." | Draw axes + line l1 (y=3x-1)
2096.86 | 2101.64 | 116.78 | 121.56 | "And y equals x plus 1 is also the equation of a line." | Draw line l2 (y=x+1)
2102.36 | 2107.80 | 122.28 | 127.72 | "Notice that since these two lines are not parallel, they intersect at one particular point." | Indicate the crossing area
2108.26 | 2118.62 | 128.18 | 138.54 | "...the point 1 comma 2 is the point that both of these lines have in common." | Plot + label intersection dot (1,2)
2119.10 | 2135.32 | 139.02 | 155.24 | "...call this line as before L1 ... name this L2 ... 1 comma 2 is ... the intersection of the two lines L1 and L2." | Label lines l1, l2; write "(1,2) in l1 ∩ l2"
2135.72 | 2144.08 | 155.64 | 164.00 | "Again, a geometric interpretation for an analytic problem. ... how much mileage I can get out of the geometric picture." | Indicate whole graph
2144.76 | 2157.24 | 164.68 | 177.16 | "...this region here has a very nice geometric interpretation. ...below this line and above this line." | Add hatching/shading between l1, l2 near the intersection
2157.60 | 2169.42 | 177.52 | 189.34 | "To be below this line, y must be less than x plus 1. And to be above this line, y must be greater than 3x minus 1." | Write braced inequalities {y<x+1, y>3x-1}
2169.80 | 2179.16 | 189.72 | 199.08 | "...a pair of simultaneous inequalities ... very easy to handle in terms of regions in the plane." | Indicate shaded region + inequality brace together
2179.82 | 2195.10 | 199.74 | 215.02 | "...since two lines can either be parallel or not parallel ... one solution, namely, the lines are not parallel and hence they intersect." | Show mini-diagram Case 1: intersecting lines -> "unique solution"
2195.54 | 2200.98 | 215.46 | 220.90 | "Or no solutions, the lines could have been parallel without intersecting, or infinitely many solutions." | Show mini-diagram Case 2: parallel distinct lines -> "no solution"
2202.00 | 2210.72 | 221.92 | 230.64 | "The two lines could have been different equations. ...the same line." | Show mini-diagram Case 3: coincident lines -> "infinitely many solutions"

Revision (style charter + user requests): see assets/charte_graphique.md;
where the table above differs, the code prevails.
"""

from manim import *
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "assets"))
from charte import *


class Lecture1Seg23(Scene):
    def at(self, t):
        """Wait until local time t (seconds)."""
        d = t - self.renderer.time
        if d > 1 / 60:
            self.wait(d)

    def construct(self):
        # ---- Part 1: two columns, line/equation | region/inequality ----
        head_l = body(r"Lines $\leftrightarrow$ equations", color=GOLD_T, size=F_SECTION).move_to([-3.2, 2.5, 0])
        head_r = body(r"Regions $\leftrightarrow$ inequalities", color=GOLD_T, size=F_SECTION).move_to([3.2, 2.5, 0])
        self.at(4.26)  # "visualize lines as equations"
        self.play(Write(head_l), run_time=1.5)
        self.at(7.6)   # "inequalities as pictures"
        self.play(Write(head_r), run_time=1.5)

        def example(x):
            ax = axes([-2, 2, 1], [-3, 5, 1], 3.8, 4.0).move_to([x, -0.6, 0])
            line = Line(ax.c2p(-4 / 3, -3), ax.c2p(4 / 3, 5), color=OBJ1, stroke_width=W_CURVE)
            return ax, VGroup(*axis_names(ax)), line

        ax_l, nm_l, line_l = example(-3.2)
        ax_r, nm_r, line_r = example(3.2)
        eq_l = formula("y = 3x+1", color=OBJ1, size=F_LABEL).next_to(line_l.get_end(), RIGHT, buff=0.15)
        region = Polygon(ax_r.c2p(-4 / 3, -3), ax_r.c2p(4 / 3, 5), ax_r.c2p(2, 5), ax_r.c2p(2, -3),
                         fill_color=BUILD, fill_opacity=0.25, stroke_width=0)
        ineq = formula("y < 3x+1", color=BUILD, size=F_BODY).move_to(ax_r.c2p(1.15, -2.2))

        self.at(11.14)  # "if we have the equation of a line"
        self.play(Create(ax_l), Write(nm_l), run_time=3.6)
        self.play(Create(line_l), run_time=4.4)
        self.at(19.38)  # "y equals, say, 3x plus 1"
        self.play(Write(eq_l), run_time=2.0)
        self.at(22.0)
        self.play(Create(ax_r), Write(nm_r), Create(line_r), run_time=3.0)
        self.at(25.52)  # "what is this region here?"
        self.play(FadeIn(region), run_time=1.0)
        self.at(26.58)  # "heights lie below"
        self.play(Write(ineq), run_time=2.0)
        self.at(32.60)  # rough sketch
        self.play(Indicate(VGroup(line_r, region), color=BUILD, scale_factor=1.04), run_time=14.10)

        # ---- 0:47: erase headings and figures ----
        self.at(47.05)
        self.play(FadeOut(head_l, head_r, ax_l, nm_l, line_l, eq_l,
                          ax_r, nm_r, line_r, region, ineq), run_time=0.8)
        head = title("Simultaneous equations")
        self.at(52.5)
        self.play(Write(head), run_time=2.5)

        # ---- Algebra (left column), brace on the left ----
        X = -3.3
        system = formula(r"\begin{cases} y = 3x-1 \\ y = x+1 \end{cases}").move_to([X, 1.65, 0])
        self.at(56.24)
        self.play(Write(system), run_time=3.26)
        eq1 = formula("x+1 = 3x-1").move_to([X, 0.5, 0])
        self.at(60.12)
        self.play(Write(eq1), run_time=10.58)
        eq2 = formula("2x = 2").move_to([X, -0.15, 0])
        eq3 = formula("x = 1").move_to([X, -0.8, 0])
        self.at(71.00)
        self.play(Write(eq2), run_time=3.0)
        self.play(Write(eq3), run_time=3.24)
        sol = formula("(1,2)", size=F_MAIN).move_to([X, -1.7, 0])
        self.at(77.90)
        self.play(Write(sol), run_time=6.0)
        sol_box = boxed(sol)
        self.play(Create(sol_box), run_time=2.48)
        self.at(87.86)
        self.play(Indicate(VGroup(sol, sol_box), color=GOLD_T, scale_factor=1.2), run_time=8.36)
        self.at(97.38)
        self.play(Indicate(VGroup(system, eq1, eq2, eq3, sol, sol_box), color=GOLD_T,
                           scale_factor=1.04), run_time=6.9)

        # ---- Picture (right column), to scale ----
        ax = axes([-3, 3, 1], [-4, 5, 1], 5.0, 4.8).move_to([2.9, -0.5, 0])
        names = VGroup(*axis_names(ax))
        l1 = Line(ax.c2p(-1, -4), ax.c2p(2, 5), color=OBJ1, stroke_width=W_CURVE)
        l1_eq = formula("y=3x-1", color=OBJ1, size=F_LABEL).next_to(l1.get_end(), RIGHT, buff=0.15)
        l2 = Line(ax.c2p(-3, -2), ax.c2p(3, 4), color=OBJ2, stroke_width=W_CURVE)
        l2_eq = formula("y=x+1", color=OBJ2, size=F_LABEL).next_to(l2.get_end(), RIGHT, buff=0.15)
        self.at(105.24)
        self.play(Create(ax), Write(names), run_time=4.0)
        self.play(Create(l1), Write(l1_eq), run_time=5.82)
        self.at(116.78)
        self.play(Create(l2), Write(l2_eq), run_time=4.78)

        marker = Circle(radius=0.18, color=INK, stroke_width=2).move_to(ax.c2p(1, 2))
        self.at(122.28)
        self.play(Create(marker), run_time=5.44)
        dot12 = point(ax.c2p(1, 2), INK)
        label12 = formula("(1,2)", size=F_LABEL).next_to(dot12, DR, buff=0.06)
        self.at(128.18)
        self.play(FadeOut(marker), run_time=0.5)
        self.play(FadeIn(dot12, scale=1.5), Write(label12), run_time=9.36)

        l1_name = formula(r"\ell_1", color=OBJ1, size=F_BODY).next_to(l1.get_start(), LEFT, buff=0.15)
        l2_name = formula(r"\ell_2", color=OBJ2, size=F_BODY).next_to(l2.get_start(), DOWN, buff=0.15)
        membership = formula(r"(1,2) \in \ell_1 \cap \ell_2").move_to([X, -2.6, 0])
        self.at(139.02)
        self.play(Write(l1_name), run_time=4.0)
        self.play(Write(l2_name), run_time=4.0)
        self.play(Write(membership), run_time=8.22)

        graph = VGroup(ax, names, l1, l2, l1_eq, l2_eq, l1_name, l2_name, dot12, label12)
        self.at(155.64)
        self.play(Indicate(graph, color=GOLD_T, scale_factor=1.02), run_time=8.36)

        # ---- Region y < x+1 and y > 3x-1 ; inequalities on the left ----
        hatch = VGroup(*[
            Line(ax.c2p(x, 3 * x - 1), ax.c2p(x, x + 1), color=BUILD, stroke_width=W_BUILD)
            for x in [-0.95 + 0.2 * i for i in range(10)]
        ])
        ineqs = formula(r"\begin{cases} y < x+1 \\ y > 3x-1 \end{cases}", size=F_MAIN).move_to([X, 0.3, 0])
        self.at(164.68)
        self.play(FadeOut(system, eq1, eq2, eq3, sol, sol_box, membership), run_time=0.5)
        self.play(Create(hatch), run_time=6.5)
        self.at(171.96)  # "below this line and above this line"
        self.play(Write(ineqs), run_time=2.5)
        self.at(179.62)  # "y must be less than x plus 1"
        self.play(Indicate(l2, color=OBJ2, scale_factor=1.04), run_time=4.0)
        self.at(184.32)  # "y must be greater than 3x minus 1"
        self.play(Indicate(l1, color=OBJ1, scale_factor=1.04), run_time=4.2)
        self.at(189.72)
        self.play(Indicate(hatch, color=GOLD_T, scale_factor=1.0),
                  Indicate(ineqs, color=BUILD, scale_factor=1.06), run_time=9.36)

        # ---- Three cases ----
        self.at(199.74)
        self.play(FadeOut(graph, hatch, ineqs), run_time=1.0)
        cases_head = body("Three cases", size=F_SECTION).move_to([0, 2.2, 0])
        self.play(Write(cases_head), run_time=1.0)

        def mini(x):
            return axes([-3, 3, 1], [-4, 5, 1], 2.8, 3.0).move_to([x, -0.2, 0])

        def seg(a, m, b, x0, x1, color, **kw):
            return Line(a.c2p(x0, m * x0 + b), a.c2p(x1, m * x1 + b), color=color,
                        stroke_width=W_CURVE, **kw)

        def caption(text, a, color=INK):
            return body(text, color=color).move_to([a.get_x(), -2.4, 0])

        a1, a2, a3 = mini(-3.9), mini(0), mini(3.9)
        c1 = VGroup(seg(a1, 3, -1, -1, 2, OBJ1), seg(a1, 1, 1, -3, 3, OBJ2),
                    point(a1.c2p(1, 2), INK))
        self.play(Create(a1), Create(c1), Write(caption("One solution", a1)), run_time=13.28)

        # "no solutions": both parallel lines at once (same slope 1)
        c2 = [seg(a2, 1, 2, -3, 3, OBJ1), seg(a2, 1, -1, -3, 3, OBJ2)]
        self.at(215.62)
        self.play(FadeIn(a2), *[Create(line) for line in c2],
                  Write(caption("No solution", a2, WRONG)), run_time=1.0)

        # coincident: one line, the second one dashed on top of it
        under = seg(a3, 1, 1, -3, 3, OBJ1)
        over = DashedLine(a3.c2p(-3, -2), a3.c2p(3, 4), color=OBJ2, stroke_width=W_CURVE,
                          dash_length=0.18)
        self.at(219.0)  # "or infinitely many solutions"
        self.play(FadeIn(a3), Create(under), Write(caption("Infinitely many solutions", a3)),
                  run_time=1.8)
        self.at(221.92)  # "The two lines could have been different equations"
        self.play(Create(over), run_time=8.0)
        self.at(230.616)
