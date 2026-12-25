"""
Lecture 3, sequence 16 - Semi-concrete illustration: rotate and flip a curve, then rename the axes.
Board 4 (left): (i) y up, x right, convex curve from the origin, y=f(x) and x=f^-1(y); (ii) x up, y to the left,
the same curve turned; (iii) x up, y to the right, x=f^-1(y); added [dark]: (y) beside x, (x) beside y, y=f^-1(x).
Source: work/audio.mp3, [1437.66 s, 1574.68 s], target duration 137.02 s.
Times below are local: t_local = t_abs - 1437.66 (faster-whisper word timestamps, work/timestamps.json).

local  | abs     | spoken cue                                                  | visual action
  0.10 | 1437.76 | "Let's look at this"                                        | the previous graphs leave
  1.60 | 1439.26 | "a little bit more concretely"                              | axes at the centre
  8.60 | 1446.26 | "let's suppose this is the curve I've drawn"                | Create the curve
 12.20 | 1449.86 | "y equals f of x"                                           | Write y = f(x)
 15.00 | 1452.66 | "x equals f inverse of y"                                   | Write x = f^-1(y)
 23.10 | 1460.76 | "with the y-axis as my horizontal axis"                     | Indicate the y-axis
 30.00 | 1467.66 | "axes will not change this equation"                        | Indicate the equation
 38.80 | 1476.46 | "So the idea is what?"                                      | graph to the left, a copy of it on the right
 41.80 | 1479.46 | "rotate this thing through 90 degrees"                      | the copy turns counterclockwise
 51.80 | 1489.46 | "Flip this with respect to the x-axis"                      | the copy folds over around the x-axis
 61.00 | 1498.66 | "x equals f inverse of y here"                              | Indicate it on the left
 63.60 | 1501.26 | "and x equals f inverse of y here"                          | Write it on the right
 65.90 | 1503.56 | "are the same equation"                                     | Indicate both
 72.00 | 1509.66 | "use this as the axis of inputs here"                       | the y-axis on the left
 77.60 | 1515.26 | "make this axis orient ... the horizontal axis"             | the y-axis on the right
 94.00 | 1531.66 | "call the horizontal axis the x-axis"                       | (x) beside y
 97.60 | 1535.26 | "and the vertical axis the y-axis"                          | (y) beside x
106.10 | 1543.76 | "now this becomes y equals f inverse of x"                  | new letters and y = f^-1(x)
116.70 | 1554.36 | "horizontal axis, in both cases, ... the x-axis"            | Indicate both letters x
120.40 | 1558.06 | "the vertical axis, the y-axis"                             | Indicate both letters y
123.00 | 1560.66 | "this would be the curve y equals f of x"                   | Indicate the left curve and its name
127.00 | 1564.66 | "this would be the curve y equals f inverse of x"           | Indicate the right curve and its name
137.02 | 1574.68 | (start of segment 17)                                       | end

Every point of the right graph is carried by the same matrix as its axes: (x, y) goes to (-y, x), then to
(y, x). The third picture is therefore exactly the graph of the inverse of the first one.
Off-board (to report): nothing; the board stacks the three pictures, here a copy moves from one to the next.
"""

import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "assets"))
from manim import *
from charte import *

T0 = 1437.66       # absolute start of the sequence in audio.mp3
DURATION = 137.02  # 1574.68 - 1437.66

X_END, Y_END, STUB = 3.1, 4.0, 0.35      # longueurs des demi-axes
T_MAX = 2.6                              # abscisse du bout de la courbe


def phi(t):
    """Courbe du tableau : part de l'origine, convexe, monte vite ; phi(2.6) = 3.5."""
    return 0.3 * t + 0.4024 * t ** 2


def motion(turn, fold):
    """Matrice : rotation de turn (rad), puis pli de fold (rad) autour de l'axe vertical de l'ecran."""
    c, s, k = np.cos(turn), np.sin(turn), np.cos(fold)
    return np.array([[k * c, -k * s, 0], [s, c, 0], [0, 0, 0]])


class Lecture03Seg16(Scene):
    def until(self, t):
        """Attend jusqu'au temps local t (s), cale sur la table des reperes."""
        dt = t - self.renderer.time
        if dt > 1 / 60:
            self.wait(dt)

    def cue(self, start, end, *anims):
        self.until(start)
        self.play(*anims, run_time=end - start)

    def construct(self):
        # ---- Final state of seg15 ----
        prev = final_state(__file__, 15)
        self.add(*prev.mobjects)
        head = prev.head
        self.cue(0.10, 0.60, *[FadeOut(m) for m in others(self, head)])

        def half_axis(a, b):
            return Arrow(a, b, buff=0, color=MUTED, stroke_width=W_AXIS, tip_length=TIP,
                         max_tip_length_to_length_ratio=1, max_stroke_width_to_length_ratio=100)

        def graph(origin, s=1.0, turn=0.0, fold=0.0, color=OBJ1):
            """[axe x, axe y, courbe, lettre x, lettre y] dans la position (turn, fold)."""
            o = np.array([*origin, 0.0])
            m = motion(turn, fold) * s
            curve = ParametricFunction(lambda t: np.array([t, phi(t), 0]), t_range=[0, T_MAX, 0.02],
                                       color=color, stroke_width=W_CURVE)
            g = VGroup(half_axis(LEFT * STUB, RIGHT * X_END), half_axis(DOWN * STUB, UP * Y_END), curve)
            for part in g.get_family():
                if len(part.points):
                    part.points = o + part.points @ m.T
            lx = formula("x", color=MUTED, size=F_LABEL)
            ly = formula("y", color=MUTED, size=F_LABEL)
            lx.move_to(o + (X_END * s + 0.25) * np.array([np.cos(turn), np.sin(turn), 0]))
            # pendant le pli, la lettre y passe sous le pied de l'axe vertical
            tip = np.array([-np.cos(fold) * np.sin(turn), np.cos(turn), 0])
            dip = (STUB * s + 0.32) * np.sin(fold) if 0 < fold < PI else 0
            ly.move_to(o + (Y_END * s + 0.25) * tip + DOWN * dip)
            g.add(lx, ly)
            return g

        # ---- The curve ----
        C = graph((-1.3, -2.2))
        self.cue(1.60, 3.20, GrowArrow(C[0]), GrowArrow(C[1]), FadeIn(C[3], C[4]))
        # 1446.3 "let's suppose this is the curve I've drawn in here"
        self.cue(8.60, 11.40, Create(C[2], rate_func=linear))

        def equations(x, y, size=F_MAIN):
            a = formula("y", "=", "f(x)", color=OBJ1, size=size)
            b = formula("x", "=", "f^{-1}(y)", color=OBJ2, size=size)
            a.move_to(np.array([x, y, 0]), aligned_edge=LEFT)
            b.move_to(np.array([x, y - 0.75 * size / F_MAIN, 0]), aligned_edge=LEFT)
            return a, b

        e1, e2 = equations(1.95, 1.2)
        self.cue(12.00, 13.30, Write(e1))
        self.cue(15.00, 16.60, Write(e2))
        # 1461.0 "but now with the y-axis as my horizontal axis"
        self.cue(23.10, 25.80, VGroup(C[1], C[4]).animate(rate_func=there_and_back_with_pause).set_color(BUILD))
        # 1467.6 "axes will not change this equation"
        self.cue(30.00, 32.00, Indicate(e1, color=OBJ1, scale_factor=1.12), Indicate(e2, color=OBJ2, scale_factor=1.12))

        # ---- Rotation, then flip ----
        # 1476.76 "So the idea is what?"
        s = 0.82
        LO, RO = (-5.1, -1.7), (2.95, -1.7)
        L, R = graph(LO, s), graph(RO, s)
        f1, f2 = equations(-2.55, 1.0, F_BODY)
        self.cue(38.80, 40.20, ReplacementTransform(C, L), ReplacementTransform(e1, f1), ReplacementTransform(e2, f2))
        self.cue(40.20, 41.40, FadeIn(R))
        # 1479.9 "rotate this thing through 90 degrees."
        self.cue(41.80, 45.00, UpdateFromAlphaFunc(R, lambda m, a: m.become(graph(RO, s, turn=a * PI / 2))))
        # 1489.5 "Flip this with respect to the x-axis."
        self.cue(51.00, 51.70, VGroup(R[0], R[3]).animate.set_color(BUILD))

        def fold(m, a):
            new = graph(RO, s, PI / 2, a * PI)
            VGroup(new[0], new[3]).set_color(BUILD)
            m.become(new)

        self.cue(51.90, 54.60, UpdateFromAlphaFunc(R, fold))
        self.cue(54.80, 55.50, VGroup(R[0], R[3]).animate.set_color(MUTED))
        # 1498.7 "x equals f inverse of y here, and x equals f inverse of y here, are the same equation."
        self.cue(60.40, 62.20, Indicate(f2, color=OBJ2, scale_factor=1.12))
        g2 = formula("x", "=", "f^{-1}(y)", color=OBJ2).move_to(np.array([RO[0] + 2.4, RO[1] + 0.75, 0]))
        self.cue(63.40, 65.20, Write(g2), R[2].animate.set_color(OBJ2))
        self.cue(65.90, 67.40, Indicate(f2, color=OBJ2, scale_factor=1.12), Indicate(g2, color=OBJ2, scale_factor=1.12))
        # 1509.9 "use this as the axis of inputs here."
        self.cue(71.60, 74.60, VGroup(L[1], L[4]).animate(rate_func=there_and_back_with_pause).set_color(BUILD))
        # 1515.3 "make this axis orient so that it would be the horizontal axis"
        self.cue(77.60, 82.80, VGroup(R[1], R[4]).animate(rate_func=there_and_back_with_pause).set_color(BUILD))

        # ---- Renaming ----
        # 1528.0 "I'm not used to calling this the y-axis."
        self.cue(90.40, 91.80, Indicate(R[4], color=BUILD, scale_factor=1.6))
        # 1531.4 "agree to call the horizontal axis the x-axis and the vertical axis the y-axis"
        px = formula("(x)", color=BUILD, size=F_LABEL).next_to(R[4], DOWN, buff=0.12)
        py = formula("(y)", color=BUILD, size=F_LABEL).next_to(R[3], RIGHT, buff=0.12)
        self.cue(94.60, 96.00, FadeIn(px))
        self.cue(97.60, 99.00, FadeIn(py))
        # 1543.8 "now this becomes y equals f inverse of x"
        nx = formula("x", color=MUTED, size=F_LABEL).move_to(R[4])
        ny = formula("y", color=MUTED, size=F_LABEL).move_to(R[3])
        h2 = formula("y", "=", "f^{-1}(x)", color=OBJ2).move_to(g2)
        self.cue(105.70, 106.10, FadeOut(R[3], R[4]))
        self.cue(106.10, 107.60, ReplacementTransform(px, nx), ReplacementTransform(py, ny))
        self.cue(107.90, 110.60, FadeOut(g2[0], shift=UP * 0.3), FadeIn(h2[0], shift=UP * 0.3),
                 ReplacementTransform(g2[1], h2[1]), ReplacementTransform(g2[2], h2[2]))
        # 1554.4 "the horizontal axis, in both cases, will be called the x-axis"
        self.cue(114.00, 114.50, FadeOut(f2))
        self.cue(117.60, 119.80, Indicate(L[3], color=BUILD, scale_factor=1.6), Indicate(nx, color=BUILD, scale_factor=1.6))
        # 1558.0 "and the vertical axis, the y-axis"
        self.cue(120.40, 122.40, Indicate(L[4], color=BUILD, scale_factor=1.6), Indicate(ny, color=BUILD, scale_factor=1.6))
        # 1561.2 "then this would be the curve y equals f of x"
        self.cue(123.40, 125.60, Indicate(L[2], color=INK, scale_factor=1), Indicate(f1, color=OBJ1, scale_factor=1.15))
        # 1564.6 "and this would be the curve y equals f inverse of x."
        self.cue(127.20, 130.00, Indicate(R[2], color=INK, scale_factor=1), Indicate(h2, color=OBJ2, scale_factor=1.15))

        self.head = head
        self.keep = SimpleNamespace()
        self.until(DURATION)
