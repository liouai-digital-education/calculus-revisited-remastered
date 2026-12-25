"""
Lecture 3, sequence 20 - Curves without an inverse function: y^2 = x, then y = x^2, each cut into two pieces.
Board 5 (right, top): y^2=x, parabola opening right, C1: y=+sqrt(x) above, C2: y=-sqrt(x) below, vertical segment
at one x > 0 joining both halves. Board 5 (right, bottom): y=x^2, K1: y=x^2, x>=0 (right half), K2: y=x^2, x<0
(left half); from y1 to the curve on each side, then down to x1 (negative) and x2 (positive).
Source: work/audio.mp3, [1975.18 s, 2110.70 s], target duration 135.52 s.
Times below are local: t_local = t_abs - 1975.18 (faster-whisper word timestamps, work/timestamps.json).

local  | abs     | spoken cue                                                  | visual action
 10.60 | 1985.78 | "we have a function which is invertible"                    | Indicate y = 2x - 7 (graph of seg19 kept)
 16.20 | 1991.38 | "non-invertible?"                                           | the graph leaves
 20.90 | 1996.08 | "y equals the square root of x"                             | Write y = sqrt(x)
 28.00 | 2003.18 | "the square root of x and minus the square root of x"       | (sqrt x)^2 = x, (-sqrt x)^2 = x
 38.80 | 2013.98 | "if you square both sides here"                             | y = sqrt(x) becomes y^2 = x
 42.80 | 2017.98 | "what happens is"                                           | axes, curve y^2 = x
 49.00 | 2024.18 | "one value of x yields two values of y"                     | vertical through one x, two points
 53.90 | 2029.08 | "break this curve down into two pieces, c1 and c2"          | the halves come apart; C1, C2
 59.20 | 2034.38 | "c1 is always rising, c2 is always falling"                 | a point runs along C1, then along C2
 62.60 | 2037.78 | "at the point of vertical tangency"                         | the halves join; point and tangent at O
 71.00 | 2046.18 | "y equals the positive square root of x"                    | Write y = +sqrt(x)
 74.10 | 2049.28 | "y equals the negative square root of x"                    | Write y = -sqrt(x)
 81.80 | 2056.98 | "let's just invert this one"                                | the drawing leaves, new axes
 84.70 | 2059.88 | "the curve y equals x squared"                              | curve y = x^2
 89.20 | 2064.38 | "for a given value of y"                                    | y1 on the y-axis
 95.60 | 2070.78 | "two different values of x"                                 | arrows to the curve, down to x2 and to x1
104.60 | 2079.78 | "when you square them, you get y1"                          | Write x1^2 = x2^2 = y1
111.60 | 2086.78 | "two separate pieces"                                       | the halves take their colours, apart then joined
115.60 | 2090.78 | "k1. That would be the curve y equals x squared, where..."  | K1: y = x^2, x >= 0
124.10 | 2099.28 | "call the other one k2 ... negative values of x"            | K2: y = x^2, x < 0
133.20 | 2108.38 | "k2 would be this one over here"                            | Indicate K2
135.52 | 2110.70 | (start of segment 21)                                       | end

y^2 = x is drawn with the same unit on both axes; y = x^2 with different units (values are exact on the axes).
Blue: C1, K1; orange: C2, K2. Green stays reserved for f^-1.
Slips handled: "a function which is not single-valued ... y equals x squared" (2055 s) means not one-to-one, and
nothing on screen says otherwise; "you get a multivalued function": the text shown is only the equation.
The board's y=sqrt(x)=+-sqrt(x) states the problem, it is not an identity: the two squares are written instead.
Off-board (to report): (sqrt x)^2 = x, (-sqrt x)^2 = x, x1^2 = x2^2 = y1 (spoken), the halves coming apart, the
moving points, the short vertical tangent at O.
"""

import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "assets"))
from manim import *
from charte import *

T0 = 1975.18       # absolute start of the sequence in audio.mp3
DURATION = 135.52  # 2110.70 - 1975.18


class Lecture03Seg20(Scene):
    def until(self, t):
        """Attend jusqu'au temps local t (s), cale sur la table des reperes."""
        dt = t - self.renderer.time
        if dt > 1 / 60:
            self.wait(dt)

    def cue(self, start, end, *anims):
        self.until(start)
        self.play(*anims, run_time=end - start)

    def construct(self):
        # ---- Final state of seg19 ----
        prev = final_state(__file__, 19)
        self.add(*prev.mobjects)
        head, k = prev.head, prev.keep
        # 1985.18 "we have a function which is invertible."
        self.cue(10.60, 12.80, Indicate(k.l1, color=INK, scale_factor=1), Indicate(k.m1, color=OBJ1, scale_factor=1.12))
        # 1990.08 "which is non-invertible?"
        self.cue(16.20, 16.80, *[FadeOut(m) for m in others(self, head)])

        # ---- y = sqrt(x) ----
        # 1995.58 "when y equals the square root of x"
        root = formula("y", "=", r"\sqrt{x}", size=F_MAIN).move_to(np.array([0, 0.9, 0]))
        self.cue(20.40, 22.20, Write(root))
        # 2003.18 "the square root of x and minus the square root of x ... when you square them, you get the same result"
        s1 = formula(r"\left(\sqrt{x}\right)^2", "=x", size=F_MAIN).move_to(np.array([-2.2, -0.7, 0]))
        s2 = formula(r"\left(-\sqrt{x}\right)^2", "=x", size=F_MAIN).move_to(np.array([2.2, -0.7, 0]))
        self.cue(28.00, 29.20, Write(s1[0]))
        self.cue(29.50, 31.00, Write(s2[0]))
        self.cue(32.60, 34.00, Write(s1[1]), Write(s2[1]))
        # 2012.78 "if you square both sides here and think of this as being the curve y squared equals x"
        self.cue(37.60, 38.20, FadeOut(s1, s2))
        sq = formula("y^2", "=", "x", size=F_MAIN).move_to(root)
        self.cue(38.60, 40.40, *[ReplacementTransform(a, b) for a, b in zip(root, sq)])

        U = 0.84
        ax = axes([-1, 6.8, 1], [-2.8, 2.8, 1], 7.8 * U, 5.6 * U, axis_config={"include_ticks": False})
        ax.shift(np.array([-3.0, -0.3, 0]) - ax.c2p(0, 0))
        c = ax.c2p
        E = np.sqrt(6)

        def half(sign, color):
            return ParametricFunction(lambda s: c(s * s, sign * s), t_range=[0, E, 0.01], color=color,
                                      stroke_width=W_CURVE)

        whole = ParametricFunction(lambda s: c(s * s, s), t_range=[-E, E, 0.01], color=INK, stroke_width=W_CURVE)
        ns = formula("y^2", "=", "x").next_to(c(3.2, np.sqrt(3.2)), UP, buff=0.35)
        self.cue(42.60, 43.60, ReplacementTransform(sq, ns), Create(ax), FadeIn(*axis_names(ax)))
        self.cue(43.60, 46.20, Create(whole))
        # 2023.58 "one value of x yields two values of y."
        xv = 2.6
        dx = point(c(xv, 0), INK)
        v1, v2 = [guide(c(xv, 0), c(xv, s * np.sqrt(xv)), INK) for s in (1, -1)]
        h1, h2 = [point(c(xv, s * np.sqrt(xv)), INK) for s in (1, -1)]
        self.cue(48.60, 49.60, FadeIn(dx, scale=2))
        self.cue(49.80, 50.80, Create(v1), Create(v2))
        self.cue(50.80, 51.60, FadeIn(h1, scale=2), FadeIn(h2, scale=2))
        # 2029.58 "break this curve down into two pieces, c1 and c2"
        c1, c2 = half(1, OBJ1), half(-1, BUILD)
        self.cue(53.20, 53.80, FadeOut(dx, v1, v2, h1, h2, ns))
        self.remove(whole)
        self.add(c1, c2)
        self.cue(53.90, 55.60, c1.animate.shift(UP * 0.22), c2.animate.shift(DOWN * 0.22))
        n1 = formula("C_1", r"\colon", r"y=+\sqrt{x}", color=OBJ1).next_to(c(6, E), RIGHT, buff=0.3)
        n2 = formula("C_2", r"\colon", r"y=-\sqrt{x}", color=BUILD).next_to(c(6, -E), RIGHT, buff=0.3)
        self.cue(56.00, 56.70, FadeIn(n1[0]))
        self.cue(57.30, 58.00, FadeIn(n2[0]))
        # 2034.38 "c1 is always rising, c2 is always falling."
        for start, end, piece, sign in ((58.80, 60.60, c1, 1), (60.90, 62.40, c2, -1)):
            dot = point(piece.get_start(), INK)
            self.cue(start, end, UpdateFromAlphaFunc(
                dot, lambda m, s, a=sign: m.move_to(c(6 * s, a * np.sqrt(6 * s)) + UP * 0.22 * a)))
            self.remove(dot)
        # 2037.58 "We broke this thing off at the point of vertical tangency"
        self.cue(62.50, 63.70, c1.animate.shift(DOWN * 0.22), c2.animate.shift(UP * 0.22))
        cut = point(c(0, 0), INK)
        tan = Line(c(0, -0.75), c(0, 0.75), color=INK, stroke_width=W_CURVE)
        self.cue(64.10, 65.60, FadeIn(cut, scale=2), Create(tan))
        self.cue(68.20, 68.80, FadeOut(cut, tan))
        # 2046.28 "one of which is y equals the positive square root of x"
        self.cue(71.00, 72.80, Write(n1[1:]))
        self.cue(74.20, 76.20, Write(n2[1:]))

        # ---- y = x^2 ----
        # 2056.88 "let's just invert this one."
        self.cue(81.70, 82.30, *[FadeOut(m) for m in others(self, head)])
        ax = axes([-2.9, 2.9, 1], [-0.7, 6.3, 1], 6.6, 4.7, axis_config={"include_ticks": False})
        ax.shift(np.array([0, -2.35, 0]) - ax.c2p(0, 0))
        p = ax.c2p
        names = VGroup(*axis_names(ax))
        self.cue(82.60, 83.90, Create(ax), FadeIn(names))
        R = 2.35
        whole = ax.plot(lambda x: x * x, x_range=[-R, R, 0.01], color=INK, stroke_width=W_CURVE)
        ny = formula("y=x^2").next_to(p(R, R * R), RIGHT, buff=0.3)
        self.cue(84.70, 86.60, Create(whole))
        self.cue(86.60, 87.60, FadeIn(ny))
        # 2064.38 "for a given value of y, I'm in trouble."
        y1 = 2.7
        r = np.sqrt(y1)
        dy = point(p(0, y1), INK)
        ly = formula("y_1", size=F_LABEL).move_to(p(0, y1) + np.array([0.27, 0.27, 0]))
        self.cue(89.20, 90.60, FadeIn(dy, scale=2), FadeIn(ly))

        def arrow(a, b):
            return Arrow(a, b, buff=0, color=INK, stroke_width=W_BUILD, tip_length=TIP,
                         max_tip_length_to_length_ratio=1, max_stroke_width_to_length_ratio=100)

        # 2070.78 "there are two different values of x, which yield this particular result."
        for start, x, name in ((94.40, r, "x_2"), (97.00, -r, "x_1")):
            self.cue(start, start + 0.9, GrowArrow(arrow(p(0, y1), p(x, y1))))
            self.cue(start + 0.9, start + 1.8, GrowArrow(arrow(p(x, y1), p(x, 0))))
            self.cue(start + 1.8, start + 2.4, FadeIn(formula(name, size=F_LABEL).move_to(p(x, 0) + DOWN * 0.27)))
        # 2077.18 "both of these have the property that when you square them, you get y1."
        both = formula("x_1^2=x_2^2=", "y_1", size=F_MAIN).move_to(np.array([4.9, -0.3, 0]))
        self.cue(102.40, 105.80, Write(both))
        # 2085.28 "we can study this curve as two separate pieces"
        self.cue(109.40, 110.00, *[FadeOut(m) for m in others(self, head, ax, names, whole, ny)])
        k1 = ax.plot(lambda x: x * x, x_range=[0, R, 0.01], color=OBJ1, stroke_width=W_CURVE)
        k2 = ax.plot(lambda x: x * x, x_range=[-R, 0, 0.01], color=BUILD, stroke_width=W_CURVE)
        self.cue(110.60, 111.10, FadeOut(ny))
        self.remove(whole)
        self.add(k1, k2)
        self.cue(111.20, 112.40, k1.animate.shift(RIGHT * 0.22), k2.animate.shift(LEFT * 0.22))
        self.cue(113.00, 114.10, k1.animate.shift(LEFT * 0.22), k2.animate.shift(RIGHT * 0.22))
        # 2090.78 "k1. That would be the curve y equals x squared, where x is non-negative"
        m1 = formula("K_1", r"\colon", r"\ y=x^2,", r"\ x\ge 0", color=OBJ1).next_to(p(R, R * R), RIGHT, buff=0.3)
        m2 = formula("K_2", r"\colon", r"\ y=x^2,", r"\ x<0", color=BUILD).next_to(p(-R, R * R), LEFT, buff=0.3)
        self.cue(115.90, 116.70, FadeIn(m1[0]))
        self.cue(117.70, 119.40, Write(m1[1:3]))
        self.cue(119.70, 121.20, Write(m1[3]))
        # 2099.28 "call the other one k2 ... its domain is the negative values of x."
        far = m2[0].get_center()
        m2[0].next_to(p(-R, R * R), LEFT, buff=0.3)
        self.cue(124.90, 125.70, FadeIn(m2[0]))
        self.cue(127.10, 127.80, m2[0].animate.move_to(far))
        self.cue(127.90, 129.50, Write(m2[1:3]))
        self.cue(130.60, 132.20, Write(m2[3]))
        # 2108.38 "k2 would be this one over here."
        self.cue(133.20, 134.90, Indicate(k2, color=INK, scale_factor=1), Indicate(m2, color=BUILD, scale_factor=1.08))

        self.head = head
        self.keep = SimpleNamespace(k1=k1, k2=k2, m1=m1, m2=m2)
        self.until(DURATION)
