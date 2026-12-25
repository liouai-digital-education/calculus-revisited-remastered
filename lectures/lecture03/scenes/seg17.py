"""
Lecture 3, sequence 17 - The same process for the line y = 2x - 7.
Board 4 (right): y=2x-7, x=(y+7)/2; (i) y up, x right, line through (7/2, 0) and (0, -7); (ii) x up, y to the
left; (iii) x up (y) [dark], y right (x) [dark], line through (-7, 0) and (0, 7/2), x=(y+7)/2, y=(x+7)/2 [dark];
boxes around y=2x-7 and y=(x+7)/2.
Source: work/audio.mp3, [1574.68 s, 1722.36 s], target duration 147.68 s.
Times below are local: t_local = t_abs - 1574.68 (faster-whisper word timestamps, work/timestamps.json).

local  | abs     | spoken cue                                                  | visual action
  0.10 | 1574.78 | "Let's go back"                                             | the previous graphs leave
  1.40 | 1576.08 | "our problem of y equals 2x minus 7"                        | Write y = 2x - 7
 10.80 | 1585.48 | "x is equal to y plus 7 over 2"                             | Write x = (y+7)/2
 16.00 | 1590.68 | "Let's see what this thing really means"                    | formulas to the right; axes
 19.00 | 1593.68 | "plot the straight line"                                    | Create the line, then its intercepts
 31.40 | 1606.08 | "call this line y equals 2x minus 7"                        | Indicate it
 35.10 | 1609.78 | "or ... x equals y plus 7 over 2"                           | Indicate it
 45.20 | 1619.88 | "always be plotted along the x-axis"                        | Indicate the x-axis
 50.70 | 1625.38 | "dependent variable along the vertical axis"                | Indicate the y-axis
 53.40 | 1628.08 | "going through what we did before"                          | graph to the left, a copy of it on the right
 57.30 | 1631.98 | "rotate it through a positive 90 degrees"                   | the copy turns counterclockwise
 66.60 | 1641.28 | "I flip it with respect to the x-axis"                      | the copy folds over around the x-axis
 75.50 | 1650.18 | "It's x equals y plus 7 over 2"                             | Write it on the right
 79.60 | 1654.28 | "the same equation as this one"                             | Indicate both
 90.70 | 1665.38 | "let's rename this the x-axis"                              | (x) beside y
 93.40 | 1668.08 | "let's rename this the y-axis"                              | (y) beside x
 95.50 | 1670.18 | "then this becomes what? y equals x plus 7 over 2"          | new letters, y = (x+7)/2, then its intercepts
103.60 | 1678.28 | "this equation, and this equation here"                     | Indicate y = 2x - 7, then y = (x+7)/2
108.40 | 1683.08 | "inverses of one another"                                   | gold boxes
114.30 | 1688.98 | "a particular value of x and compute y this way"            | x -> (x+7)/2
121.50 | 1696.18 | "take twice the output here and subtract 7"                 | -> 2 (x+7)/2 - 7
130.00 | 1704.68 | "your original input returns"                               | = x
142.40 | 1717.08 | "the curves look different"                                 | Indicate both lines
147.68 | 1722.36 | (start of segment 18)                                       | end

Same unit on both axes. Every point of the right graph is carried by the same matrix as its axes: (x, y) goes
to (-y, x), then to (y, x); (7/2, 0) becomes (0, 7/2) and (0, -7) becomes (-7, 0).
Off-board (to report): the chain x -> (x+7)/2 -> 2 (x+7)/2 - 7 = x (spoken); the board writes no check here.
"""

import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "assets"))
from manim import *
from charte import *

T0 = 1574.68       # absolute start of the sequence in audio.mp3
DURATION = 147.68  # 1722.36 - 1574.68

U = 0.36                                    # unite commune aux deux axes
X_MIN, X_MAX, Y_MIN, Y_MAX = -2, 6, -8.5, 5


def motion(turn, fold):
    """Matrice : rotation de turn (rad), puis pli de fold (rad) autour de l'axe vertical de l'ecran."""
    c, s, k = np.cos(turn), np.sin(turn), np.cos(fold)
    return np.array([[k * c, -k * s, 0], [s, c, 0], [0, 0, 0]])


class Lecture03Seg17(Scene):
    def until(self, t):
        """Attend jusqu'au temps local t (s), cale sur la table des reperes."""
        dt = t - self.renderer.time
        if dt > 1 / 60:
            self.wait(dt)

    def cue(self, start, end, *anims):
        self.until(start)
        self.play(*anims, run_time=end - start)

    def construct(self):
        # ---- Final state of seg16 ----
        prev = final_state(__file__, 16)
        self.add(*prev.mobjects)
        head = prev.head
        self.cue(0.10, 0.60, *[FadeOut(m) for m in others(self, head)])

        def half_axis(a, b):
            return Arrow(a, b, buff=0, color=MUTED, stroke_width=W_AXIS, tip_length=TIP,
                         max_tip_length_to_length_ratio=1, max_stroke_width_to_length_ratio=100)

        def graph(origin, turn=0.0, fold=0.0, color=OBJ1):
            """[axe x, axe y, droite, points, lettre x, lettre y] dans la position (turn, fold)."""
            o = np.array([*origin, 0.0])
            m = motion(turn, fold) * U
            y0, y1 = -8.2, 4.6
            line = Line(np.array([(y0 + 7) / 2, y0, 0]), np.array([(y1 + 7) / 2, y1, 0]), color=color,
                        stroke_width=W_CURVE)
            g = VGroup(half_axis(RIGHT * X_MIN * U, RIGHT * X_MAX * U), half_axis(UP * Y_MIN * U, UP * Y_MAX * U), line)
            for part in g.get_family():
                if len(part.points):
                    scale = 1 if part is line else 1 / U
                    part.points = o + (part.points * scale) @ m.T
            g.add(VGroup(*[point(o + m @ np.array(p), BUILD) for p in ((3.5, 0, 0), (0, -7, 0))]))
            lx = formula("x", color=MUTED, size=F_LABEL)
            ly = formula("y", color=MUTED, size=F_LABEL)
            lx.move_to(o + (X_MAX * U + 0.25) * np.array([np.cos(turn), np.sin(turn), 0]))
            # pendant le pli, la lettre y passe sous le pied de l'axe vertical
            tip = np.array([-np.cos(fold) * np.sin(turn), np.cos(turn), 0])
            dip = (-X_MIN * U + 0.32) * np.sin(fold) if 0 < fold < PI else 0
            ly.move_to(o + (Y_MAX * U + 0.25) * tip + DOWN * dip)
            g.add(lx, ly)
            return g

        def eq_f(size=F_MAIN):
            return formula("y", "=", "2x-7", color=OBJ1, size=size)

        def eq_inv(size=F_MAIN):
            return formula("x", "=", r"\frac{y+7}{2}", color=OBJ2, size=size)

        # ---- One line, two names ----
        a1 = eq_f().move_to(np.array([-2.0, 0.2, 0]))
        a2 = eq_inv().move_to(np.array([2.0, 0.2, 0]))
        a2.shift(UP * (a1[1].get_y() - a2[1].get_y()))
        # 1576.7 "our problem of y equals 2x minus 7"
        self.cue(1.40, 3.60, Write(a1))
        # 1584.7 "x is equal to y plus 7 over 2."
        self.cue(11.00, 14.40, Write(a2))
        # 1591.2 "Let's see what this thing really means."
        C = graph((-1.6, 0.2))
        b1 = eq_f().move_to(np.array([1.5, 1.7, 0]), aligned_edge=LEFT)
        b2 = eq_inv().move_to(np.array([1.5, 0.75, 0]), aligned_edge=LEFT)
        self.cue(15.70, 16.40, ReplacementTransform(a2, b2))
        self.cue(16.40, 17.30, ReplacementTransform(a1, b1, path_arc=-PI / 3))
        self.cue(17.30, 18.80, GrowArrow(C[0]), GrowArrow(C[1]), FadeIn(C[4], C[5]))
        # 1593.12 "If I plot the straight line, y equals 2x minus 7, this is the line that I get."
        self.cue(19.00, 21.60, Create(C[2], rate_func=linear))

        def tags(o):
            o = np.array([*o, 0.0])
            return VGroup(formula(r"\left(\tfrac{7}{2},0\right)", size=F_LABEL).move_to(o + np.array([1.85, -0.36, 0])),
                          formula("(0,-7)", size=F_LABEL).move_to(o + np.array([0.68, -2.6, 0])))

        tc = tags((-1.6, 0.2))
        self.cue(22.20, 23.40, FadeIn(C[3][0], scale=2), FadeIn(tc[0]))
        self.cue(23.40, 24.60, FadeIn(C[3][1], scale=2), FadeIn(tc[1]))
        # 1606.0 "call this line y equals 2x minus 7, or ... x equals y plus 7 over 2."
        self.cue(31.20, 33.00, Indicate(b1, color=OBJ1, scale_factor=1.12))
        self.cue(35.00, 36.80, Indicate(b2, color=OBJ2, scale_factor=1.12))
        # 1619.2 "the independent variable always be plotted along the x-axis, the horizontal axis"
        self.cue(45.20, 49.00, VGroup(C[0], C[4]).animate(rate_func=there_and_back_with_pause).set_color(BUILD))
        # 1624.9 "and the dependent variable along the vertical axis."
        self.cue(50.10, 52.90, VGroup(C[1], C[5]).animate(rate_func=there_and_back_with_pause).set_color(BUILD))

        # ---- Rotation, then flip ----
        # 1628.1 "Again, going through what we did before, I first take this thing"
        LO, RO = (-4.55, 0.2), (3.5, 0.2)
        L, R, tl = graph(LO), graph(RO), tags(LO)
        d1 = eq_f(F_BODY).move_to(np.array([-2.05, 1.7, 0]), aligned_edge=LEFT)
        d2 = eq_inv(F_BODY).move_to(np.array([-2.05, 0.95, 0]), aligned_edge=LEFT)
        self.cue(53.30, 54.80, ReplacementTransform(C, L), ReplacementTransform(tc, tl),
                 ReplacementTransform(b1, d1), ReplacementTransform(b2, d2))
        self.cue(54.90, 56.60, FadeIn(R))
        # 1632.0 "rotate it through a positive 90 degrees."
        self.cue(57.30, 60.60, UpdateFromAlphaFunc(R, lambda m, a: m.become(graph(RO, a * PI / 2))))
        # 1641.0 "I flip it with respect to the x-axis"
        self.cue(65.60, 66.20, VGroup(R[0], R[4]).animate.set_color(BUILD))

        def fold(m, a):
            new = graph(RO, PI / 2, a * PI)
            VGroup(new[0], new[4]).set_color(BUILD)
            m.become(new)

        self.cue(66.40, 69.40, UpdateFromAlphaFunc(R, fold))
        self.cue(69.60, 70.30, VGroup(R[0], R[4]).animate.set_color(MUTED))
        # 1650.4 "It's x equals y plus 7 over 2."
        g2 = eq_inv(F_BODY).move_to(np.array([5.75, 1.15, 0]))
        self.cue(75.50, 78.20, Write(g2), R[2].animate.set_color(OBJ2))
        # 1654.0 "Again, this is the same equation as this one."
        self.cue(79.40, 81.40, Indicate(g2, color=OBJ2, scale_factor=1.15), Indicate(d2, color=OBJ2, scale_factor=1.15))

        # ---- Renaming ----
        # 1665.6 "let's rename this the x-axis, let's rename this the y-axis"
        px = formula("(x)", color=BUILD, size=F_LABEL).next_to(R[5], DOWN, buff=0.12)
        py = formula("(y)", color=BUILD, size=F_LABEL).next_to(R[4], RIGHT, buff=0.12)
        self.cue(90.90, 92.10, FadeIn(px))
        self.cue(93.40, 94.60, FadeIn(py))
        # 1671.6 "y equals x plus 7 over 2."
        nx = formula("x", color=MUTED, size=F_LABEL).move_to(R[5])
        ny = formula("y", color=MUTED, size=F_LABEL).move_to(R[4])
        h2 = formula("y", "=", r"\frac{x+7}{2}", color=OBJ2).move_to(g2)
        self.cue(95.00, 95.40, FadeOut(R[4], R[5]))
        self.cue(95.40, 96.60, ReplacementTransform(px, nx), ReplacementTransform(py, ny))
        self.cue(96.80, 98.60, FadeOut(g2[0], shift=UP * 0.3), FadeIn(h2[0], shift=UP * 0.3),
                 ReplacementTransform(g2[1], h2[1]), ReplacementTransform(g2[2], h2[2]))
        ro = np.array([*RO, 0.0])
        t1 = formula("(-7,0)", size=F_LABEL).move_to(ro + np.array([-2.15, -0.32, 0]))
        t2 = formula(r"\left(0,\tfrac{7}{2}\right)", size=F_LABEL).move_to(ro + np.array([-0.68, 1.6, 0]))
        self.cue(99.00, 100.20, FadeOut(d2), FadeIn(t1, t2))
        # 1678.4 "this equation, and this equation here ... are inverses of one another."
        self.cue(103.40, 105.00, Indicate(d1, color=OBJ1, scale_factor=1.15))
        self.cue(105.40, 107.00, Indicate(h2, color=OBJ2, scale_factor=1.15))
        self.cue(108.00, 109.20, Create(boxed(d1)), Create(boxed(h2)))

        # ---- One undoes the other ----
        # 1688.9 "if you pick a particular value of x and compute y this way"
        chain = formula("x", r"\ \to\ ", r"\frac{x+7}{2}", r"\ \to\ ", r"2\cdot\frac{x+7}{2}", "-7", "=", "x")
        chain[2].set_color(OBJ2)
        chain[4:6].set_color(OBJ1)
        chain.move_to(np.array([3.4, -2.05, 0]))
        self.cue(114.20, 115.20, Write(chain[0]))
        self.cue(115.40, 117.80, Write(chain[1:3]))
        # 1696.9 "if you now take twice the output here and subtract 7"
        self.cue(121.60, 124.20, Write(chain[3:5]))
        self.cue(128.40, 129.60, Write(chain[5]))
        # 1705.4 "your original input returns."
        self.cue(130.20, 131.60, Write(chain[6:]))
        # 1717.1 "That the curves look different"
        self.cue(142.40, 144.40, Indicate(L[2], color=INK, scale_factor=1), Indicate(R[2], color=INK, scale_factor=1))

        self.head = head
        self.keep = SimpleNamespace(chain=chain, line_l=L[2], line_r=R[2])
        self.until(DURATION)
