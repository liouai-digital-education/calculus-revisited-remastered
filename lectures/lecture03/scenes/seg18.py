"""
Lecture 3, sequence 18 - How are the graphs of f and f^-1 related? (x1, y1) on C1 gives (y1, x1) on C2.
Board 5 (left, top): C1: y=f(x), C2: y=f^-1(x); (x1,y1) in C1 -> y1=f(x1) -> x1=f^-1(y1) -> (y1,x1) in C2;
to the right, x1 <-> y1 with f over one arrow and f^-1 under the other. Board 5 (middle): the lines y=2x-7
and y=(x+7)/2 on the same axes.
Source: work/audio.mp3, [1722.36 s, 1882.36 s], target duration 160.00 s.
Times below are local: t_local = t_abs - 1722.36 (faster-whisper word timestamps, work/timestamps.json).

local  | abs     | spoken cue                                                  | visual action
  0.10 | 1722.46 | "Of course, the interesting question now"                   | the check leaves, the two graphs stay
  2.30 | 1724.66 | "if we compared these two curves"                           | Indicate the two lines
 17.30 | 1739.66 | "the idea is simply this"                                   | they leave; axes at the centre
 20.20 | 1742.56 | "y equals f of x is one of our curves"                      | curve C1 and its name
 26.40 | 1748.76 | "f is always rising"                                        | a point runs up C1
 32.60 | 1754.96 | "to plot y equals f inverse of x in the same diagram"       | curve C2 and its name
 44.00 | 1766.36 | "I have the curve y equals f of x"                          | Indicate C1
 47.00 | 1769.36 | "and also the curve y equals f inverse of x"                | Indicate C2
 53.00 | 1775.36 | "with respect to an x and y coordinate system"              | Indicate the letters x, y
 58.30 | 1780.66 | "Let me come over to here"                                  | other axes instead
 61.00 | 1783.36 | "y equals 2x minus 7 was my original curve"                 | the line and its name
 70.10 | 1792.46 | "the inverse function we saw was y equals x plus 7 over 2"  | the second line and its name
 76.90 | 1799.26 | "how are these two curves related?"                         | Indicate both lines
 79.80 | 1802.16 | "the solution goes something like this"                     | C1 and C2 again, on the left
 83.00 | 1805.36 | "the point x1, y1"                                          | the point, x1, y1
 85.00 | 1807.36 | "belongs to the curve c1"                                   | Write (x1, y1) in C1
 91.00 | 1813.36 | "that y1 is f of x1"                                        | Write => y1 = f(x1)
102.90 | 1825.26 | "x1 is f inverse of y1"                                     | Write => x1 = f^-1(y1)
110.40 | 1832.76 | "f maps x1 into y1"                                         | x1 -> y1 with f
113.80 | 1836.16 | "f inverse maps y1 into x1"                                 | y1 -> x1 with f^-1
119.80 | 1842.16 | "compare this with the curve c2"                            | Indicate C2
126.00 | 1848.36 | "the input y1"                                              | y1 on the x-axis, up to C2
130.20 | 1852.56 | "into the output x1"                                        | across to x1 on the y-axis
143.40 | 1865.76 | "saying that y1 comma x1 belongs to"                        | the point (y1, x1); Write => (y1, x1) in C2
150.00 | 1872.36 | "if x1, y1 belongs to y1 equals f of x1"                    | Indicate the first line and its point
155.00 | 1877.36 | "then y1, x1 belongs to y equals f inverse of x"            | Indicate the last line and its point
160.00 | 1882.36 | (start of segment 19)                                       | end

C1 is y = x^2/12 for x >= 0 and C2 is y = sqrt(12 x), its inverse, with the same unit on both axes; (x1, y1) and
(y1, x1) are computed with these two functions. The board gives no equation for f.
Slip handled: "invertible, meaning that f is always rising": nothing on screen says that only rising curves
are invertible. "x1, y1 belongs to y1 = f(x1)" (1870 s): the point belongs to C1.
Off-board (to report): the two curves C1 and C2 drawn here (the board only names them at this point), the
guides from the points to the axes.
"""

import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "assets"))
from manim import *
from charte import *

T0 = 1722.36       # absolute start of the sequence in audio.mp3
DURATION = 160.00  # 1882.36 - 1722.36


def f(x):
    return x ** 2 / 12


def f_inv(x):
    return np.sqrt(12 * x)


X1 = 7.2
Y1 = f(X1)         # 4.32 ; f_inv(4.32) = 7.2


class Lecture03Seg18(Scene):
    def until(self, t):
        """Attend jusqu'au temps local t (s), cale sur la table des reperes."""
        dt = t - self.renderer.time
        if dt > 1 / 60:
            self.wait(dt)

    def cue(self, start, end, *anims):
        self.until(start)
        self.play(*anims, run_time=end - start)

    def construct(self):
        # ---- Final state of seg17 ----
        prev = final_state(__file__, 17)
        self.add(*prev.mobjects)
        head, k = prev.head, prev.keep
        self.cue(0.10, 0.60, FadeOut(k.chain))
        # 1724.7 "if we compared these two curves"
        self.cue(2.30, 4.20, Indicate(k.line_l, color=INK, scale_factor=1), Indicate(k.line_r, color=INK, scale_factor=1))
        # 1734.3 "How are these two graphs related?"
        self.cue(12.00, 13.80, Indicate(k.line_l, color=INK, scale_factor=1), Indicate(k.line_r, color=INK, scale_factor=1))

        U = 0.44

        def curves(ox):
            """Axes (meme unite), C1, C2 et leurs noms ; ox = abscisse de l'origine."""
            ax = axes([-0.6, 10.2, 1], [-0.6, 10.2, 1], 10.8 * U, 10.8 * U, axis_config={"include_ticks": False})
            ax.shift(np.array([ox, -2.4, 0]) - ax.c2p(0, 0))
            c1 = ax.plot(f, x_range=[0, 9, 0.02], color=OBJ1, stroke_width=W_CURVE)
            # C2 = memes points, coordonnees echangees
            c2 = ParametricFunction(lambda t: ax.c2p(f(t), t), t_range=[0, 9, 0.02], color=OBJ2, stroke_width=W_CURVE)
            n1 = formula("C_1", r"\colon", "y=f(x)", color=OBJ1).next_to(ax.c2p(9, f(9)), RIGHT, buff=0.32)
            n2 = formula("C_2", r"\colon", "y=f^{-1}(x)", color=OBJ2).next_to(ax.c2p(f(9), 9), RIGHT, buff=0.32)
            return ax, VGroup(*axis_names(ax)), c1, c2, n1, n2

        # ---- C1 and C2 on the same axes ----
        # 1739.2 "If we do that, the idea is simply this."
        self.cue(17.20, 17.80, *[FadeOut(m) for m in others(self, head)])
        ax, names, c1, c2, n1, n2 = curves(-2.6)
        self.cue(17.80, 19.40, Create(ax), FadeIn(names))
        # 1742.0 "Let's suppose we have y equals f of x is one of our curves."
        self.cue(20.20, 22.20, Create(c1, rate_func=linear))
        self.cue(22.20, 23.60, Write(n1))
        # 1748.8 "f is always rising and it's unbroken"
        runner = point(ax.c2p(0, 0), BUILD)
        self.cue(26.30, 26.50, FadeIn(runner))
        self.cue(26.50, 28.70, UpdateFromAlphaFunc(runner, lambda m, s: m.move_to(ax.c2p(9 * s, f(9 * s)))))
        self.cue(28.70, 29.00, FadeOut(runner))
        # 1755.0 "to plot y equals f inverse of x in the same diagram"
        self.cue(32.60, 34.40, Create(c2, rate_func=linear))
        self.cue(34.40, 36.60, Write(n2))
        # 1766.4 "suppose I have the curve y equals f of x and also the curve y equals f inverse of x"
        self.cue(44.00, 46.00, Indicate(c1, color=INK, scale_factor=1), Indicate(n1, color=OBJ1, scale_factor=1.1))
        self.cue(47.00, 49.20, Indicate(c2, color=INK, scale_factor=1), Indicate(n2, color=OBJ2, scale_factor=1.1))
        # 1775.4 "with respect to an x and y coordinate system?"
        self.cue(53.00, 54.80, *[Indicate(m, color=BUILD, scale_factor=1.6) for m in names])

        # ---- The two lines ----
        # 1780.5 "Let me come over to here for a moment."
        self.cue(58.20, 58.80, FadeOut(ax, names, c1, c2, n1, n2))
        V = 0.29
        bx = axes([-8.2, 9, 1], [-7.8, 9, 1], 17.2 * V, 16.8 * V, axis_config={"include_ticks": False})
        bx.shift(np.array([-0.3, -0.62, 0]) - bx.c2p(0, 0))
        bn = VGroup(*axis_names(bx))
        self.cue(58.80, 60.00, Create(bx), FadeIn(bn))
        l1 = bx.plot(lambda x: 2 * x - 7, x_range=[-0.2, 7.75, 0.05], color=OBJ1, stroke_width=W_CURVE)
        l2 = bx.plot(lambda x: (x + 7) / 2, x_range=[-7.9, 8.6, 0.05], color=OBJ2, stroke_width=W_CURVE)
        m1 = formula("y=2x-7", color=OBJ1).next_to(bx.c2p(7.6, 8.5), LEFT, buff=0.25)
        m2 = formula(r"y=\frac{x+7}{2}", color=OBJ2).next_to(bx.c2p(8.6, 7.8), RIGHT, buff=0.25)
        # 1782.6 "Notice that y equals 2x minus 7 was my original curve"
        self.cue(61.00, 63.60, Create(l1, rate_func=linear), Write(m1))
        # 1792.2 "the inverse function we saw was y equals x plus 7 over 2."
        self.cue(70.40, 73.60, Create(l2, rate_func=linear), Write(m2))
        # 1799.2 "how are these two curves related?"
        self.cue(76.90, 78.70, Indicate(l1, color=INK, scale_factor=1), Indicate(l2, color=INK, scale_factor=1))

        # ---- (x1, y1) on C1, (y1, x1) on C2 ----
        # 1802.04 "And the solution goes something like this."
        self.cue(79.50, 80.00, FadeOut(bx, bn, l1, l2, m1, m2))
        ax, names, c1, c2, n1, n2 = curves(-5.0)
        P = ax.c2p
        self.cue(80.10, 81.90, FadeIn(ax, names, c1, c2, n1, n2))

        def guides(x, y):
            return guide(P(x, 0), P(x, y), BUILD), guide(P(0, y), P(x, y), BUILD)

        def on_x(tex, x):
            return formula(tex, size=F_LABEL).move_to(P(x, 0) + DOWN * 0.28)

        def on_y(tex, y):
            return formula(tex, size=F_LABEL).move_to(P(0, y) + LEFT * 0.3)

        Q = point(P(X1, Y1), BUILD)
        q_name = formula("(x_1,y_1)", size=F_LABEL).move_to(P(X1, Y1) + np.array([0.72, -0.18, 0]))
        qv, qh = guides(X1, Y1)
        # 1804.3 "Let's suppose that the point x1, y1 belongs to the curve c1."
        self.cue(83.00, 85.00, FadeIn(Q, scale=2), FadeIn(q_name), Create(qv), Create(qh),
                 FadeIn(on_x("x_1", X1), on_y("y_1", Y1)))

        def row(y, *parts):
            m = formula(*parts, size=F_MAIN)
            return m.move_to(np.array([2.9, y, 0]), aligned_edge=LEFT)

        TOP, DY = 1.7, 0.85
        r1 = row(TOP, r"(x_1,y_1)\in", " C_1")
        r1[1].set_color(OBJ1)
        r2 = row(TOP - DY, r"\Rightarrow\ ", "y_1=", "f", "(x_1)")
        r2[2].set_color(OBJ1)
        r3 = row(TOP - 2 * DY, r"\Rightarrow\ ", "x_1=", "f^{-1}", "(y_1)")
        r3[2].set_color(OBJ2)
        r4 = row(TOP - 3 * DY, r"\Rightarrow\ ", r"(y_1,x_1)\in", " C_2")
        r4[2].set_color(OBJ2)
        r1.align_to(r2[1], LEFT)
        self.cue(85.10, 87.20, Write(r1))
        # 1813.4 "that y1 is f of x1"
        self.cue(91.00, 93.40, Write(r2))
        # 1818.4 "if y1 is f of x1, that means if you interchange the input and the output"
        self.cue(96.40, 98.40, Indicate(r2[1:], color=None, scale_factor=1.1))
        # 1825.4 "That x1 is f inverse of y1."
        self.cue(102.90, 105.60, Write(r3))

        # 1833.3 "if f maps x1 into y1, f inverse maps y1 into x1 by definition"
        yy = -1.6
        mx, my = formula("x_1", size=F_MAIN).move_to([3.3, yy, 0]), formula("y_1", size=F_MAIN).move_to([5.7, yy, 0])
        fwd = Arrow([3.7, yy + 0.12, 0], [5.3, yy + 0.12, 0], buff=0, color=OBJ1, stroke_width=3.5, tip_length=0.2)
        bwd = Arrow([5.3, yy - 0.12, 0], [3.7, yy - 0.12, 0], buff=0, color=OBJ2, stroke_width=3.5, tip_length=0.2)
        nf = formula("f", color=OBJ1).next_to(fwd, UP, buff=0.1)
        ng = formula("f^{-1}", color=OBJ2).next_to(bwd, DOWN, buff=0.1)
        self.cue(109.60, 110.40, FadeIn(mx, my))
        self.cue(110.60, 112.20, GrowArrow(fwd), FadeIn(nf))
        self.cue(113.40, 115.40, GrowArrow(bwd), FadeIn(ng))
        # 1840.2 "Now you see, compare this with the curve c2."
        self.cue(118.60, 119.10, FadeOut(mx, my, fwd, bwd, nf, ng))
        self.cue(120.60, 123.00, Indicate(c2, color=INK, scale_factor=1), Indicate(n2, color=OBJ2, scale_factor=1.1))
        # 1848.3 "That the input y1 maps into the output x1."
        rv, rh = guide(P(Y1, 0), P(Y1, X1), BUILD), guide(P(Y1, X1), P(0, X1), BUILD)
        self.cue(126.20, 127.80, FadeIn(on_x("y_1", Y1)))
        self.cue(128.30, 130.00, Create(rv))
        self.cue(130.20, 131.40, Create(rh))
        self.cue(131.40, 132.20, FadeIn(on_y("x_1", X1)))
        # 1864.6 "that's another way of saying that y1 comma x1 belongs to the curve c2."
        R = point(P(Y1, f_inv(Y1)), BUILD)
        r_name = formula("(y_1,x_1)", size=F_LABEL).move_to(P(Y1, X1) + np.array([0.72, -0.18, 0]))
        self.cue(143.40, 145.00, FadeIn(R, scale=2), FadeIn(r_name))
        self.cue(145.10, 148.00, Write(r4))
        # 1870.8 "if x1, y1 belongs to y1 equals f of x1"
        self.cue(150.20, 152.60, Indicate(r1, color=None, scale_factor=1.12), Indicate(q_name, color=BUILD, scale_factor=1.25))
        # 1877.0 "then y1, x1 belongs to y equals f inverse of x."
        self.cue(155.20, 158.00, Indicate(r4[1:], color=None, scale_factor=1.12),
                 Indicate(r_name, color=BUILD, scale_factor=1.25))

        self.head = head
        self.keep = SimpleNamespace()
        self.until(DURATION)
