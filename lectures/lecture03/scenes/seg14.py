"""
Lecture 3, sequence 14 - One curve, two equations: y = f(x) and x = f^-1(y).
Board 3 (right, top): convex rising curve; y=f(x), x=f^-1(y) [dark]; y=10^x, x=log y with the subscript 10
added live; path x1 -> curve -> y1 with white arrows, opposite arrowheads [dark] on the same segments.
Source: work/audio.mp3, [1236.56 s, 1310.34 s], target duration 73.78 s.
Times below are local: t_local = t_abs - 1236.56 (faster-whisper word timestamps, work/timestamps.json).

local  | abs     | spoken cue                                                  | visual action
  0.10 | 1236.66 | "let's look at this more abstractly"                        | the sine leaves
  1.40 | 1237.96 | "more abstractly"                                           | axes
  3.20 | 1239.76 | "Here I have drawn a curve"                                 | Create the curve
  6.60 | 1243.16 | "and always rising"                                         | a point runs up the curve
 11.50 | 1248.06 | "the equation is y equals f of x"                           | Write y = f(x)
 15.60 | 1252.16 | "x equals f inverse y"                                      | Write x = f^-1(y)
 24.30 | 1260.86 | "y equals 10 to the x"                                      | Write y = 10^x
 30.00 | 1266.56 | "x equals log y"                                            | Write x = log y
 34.60 | 1271.16 | "you don't usually write base 10"                           | the subscript 10
 40.00 | 1276.56 | "Two different ways of expressing the same curve"           | Indicate both, then the curve
 45.40 | 1281.96 | "whether I write y equals f of x"                           | Indicate y = f(x)
 47.40 | 1283.96 | "or x equals f inverse y"                                   | Indicate x = f^-1(y)
 55.60 | 1292.16 | "if I start with x1"                                        | x1
 57.30 | 1293.86 | "by going this way"                                         | blue arrows up, then left
 60.20 | 1296.76 | "the output y1"                                             | y1
 62.90 | 1299.46 | "if I start with y1"                                        | Indicate y1
 64.80 | 1301.36 | "and reverse the arrows"                                    | green arrows right, then down
 66.50 | 1303.06 | "wind up with x1"                                           | Indicate x1
 70.20 | 1306.76 | "which of the two variables is being emphasized"            | Indicate y, then x, in the equations
 73.78 | 1310.34 | (start of segment 15)                                       | end

The curve drawn is y = 10^x up to the scale of the axes (it cuts the y-axis at 1).
Off-board (to report): the point running up the curve. The board double-underlines y and x; here a light zoom.
"""

import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "assets"))
from manim import *
from charte import *

T0 = 1236.56       # absolute start of the sequence in audio.mp3
DURATION = 73.78   # 1310.34 - 1236.56


def rise(x):
    """10^(kx), k choisi pour passer par (5.9, 8.8)."""
    return 8.8 ** (x / 5.9)


class Lecture03Seg14(Scene):
    def until(self, t):
        """Attend jusqu'au temps local t (s), cale sur la table des reperes."""
        dt = t - self.renderer.time
        if dt > 1 / 60:
            self.wait(dt)

    def cue(self, start, end, *anims):
        self.until(start)
        self.play(*anims, run_time=end - start)

    def construct(self):
        # ---- Final state of seg13 ----
        prev = final_state(__file__, 13)
        self.add(*prev.mobjects)
        head = prev.head
        self.cue(0.10, 0.60, *[FadeOut(m) for m in others(self, head)])

        ax = axes([-0.6, 7.4, 1], [-0.7, 9.6, 1], 6.0, 4.8, axis_config={"include_ticks": False})
        ax.shift(np.array([0, -0.35, 0]) - ax.get_center())
        nx, ny = axis_names(ax)
        P = ax.c2p
        self.cue(1.40, 2.80, Create(ax), FadeIn(nx, ny))
        # 1239.74 "Here I have drawn a curve which is continuous and always rising"
        curve = ax.plot(rise, x_range=[0, 5.9, 0.02], color=OBJ1, stroke_width=W_CURVE)
        self.cue(3.20, 5.80, Create(curve, rate_func=linear))
        runner = point(P(0, 1), BUILD)
        self.cue(6.40, 6.60, FadeIn(runner))
        self.cue(6.60, 8.40, UpdateFromAlphaFunc(runner, lambda m, s: m.move_to(P(5.9 * s, rise(5.9 * s)))))
        self.cue(8.40, 8.70, FadeOut(runner))

        def equation(y, *parts, color):
            m = formula(*parts, color=color, size=F_MAIN)
            return m.move_to(np.array([4.0, y, 0])).align_to(np.array([3.4, 0, 0]), LEFT)

        # 1247.9 "If the equation is y equals f of x, the inverse is written what? x equals f inverse y."
        e1 = equation(1.55, "y", "=", "f(x)", color=OBJ1)
        e2 = equation(0.8, "x", "=", "f^{-1}(y)", color=OBJ2)
        self.cue(11.50, 13.50, Write(e1))
        self.cue(15.60, 17.60, Write(e2))
        # 1260.3 "Suppose the curve happens to represent y equals 10 to the x."
        t1 = equation(-0.6, "y", "=", "10^x", color=OBJ1)
        t2 = equation(-1.35, "x", "=", r"\log", "y", color=OBJ2)
        t3 = equation(-1.35, "x", "=", r"\log_{10}", "y", color=OBJ2)
        t3.shift(t2[0].get_center() - t3[0].get_center())
        self.cue(25.30, 27.40, Write(t1))
        self.cue(30.00, 31.80, Write(t2))
        # 1271.2 "you don't usually write base 10"
        self.cue(34.60, 35.80, ReplacementTransform(t2[:2], t3[:2]), ReplacementTransform(t2[2], t3[2][:3]),
                 ReplacementTransform(t2[3], t3[3]), FadeIn(t3[2][3:]))
        self.remove(*t3.get_family())
        self.add(t3)
        # 1276.1 "Two different ways of expressing the same curve."
        self.cue(39.40, 41.20, LaggedStart(Indicate(t1, color=OBJ1, scale_factor=1.12),
                                           Indicate(t3, color=OBJ2, scale_factor=1.12), lag_ratio=0.5))
        self.cue(41.40, 42.80, Indicate(curve, color=BUILD, scale_factor=1))
        # 1281.9 "whether I write y equals f of x or x equals f inverse y, I have the same curve"
        self.cue(45.20, 46.60, Indicate(e1, color=OBJ1, scale_factor=1.12))
        self.cue(47.40, 48.80, Indicate(e2, color=OBJ2, scale_factor=1.12))
        self.cue(49.60, 51.00, Indicate(curve, color=BUILD, scale_factor=1))
        self.cue(52.30, 52.80, FadeOut(t1, t3))

        # ---- Input and output ----
        x1 = 4.3
        y1 = rise(x1)
        foot, top, side = P(x1, 0), P(x1, y1), P(0, y1)
        lx = formula("x_1").move_to(foot + DOWN * 0.3)
        ly = formula("y_1").move_to(side + LEFT * 0.36)

        def arrow(a, b, color):
            return Arrow(a, b, buff=0, color=color, stroke_width=3.5, tip_length=0.2)

        # 1292.36 "if I start with x1, by going this way, my function determines the output y1."
        self.cue(55.40, 56.40, FadeIn(lx))
        up, left = arrow(foot, top, OBJ1), arrow(top, side, OBJ1)
        self.cue(57.30, 58.50, GrowArrow(up))
        self.cue(58.50, 60.10, GrowArrow(left))
        self.cue(60.20, 61.20, FadeIn(ly))
        # 1298.9 "Inversely, if I start with y1 and reverse the arrows, I wind up with x1."
        self.cue(62.90, 64.10, Indicate(ly, color=BUILD, scale_factor=1.3))
        right, down = arrow(side, top, OBJ2), arrow(top, foot, OBJ2)
        self.cue(64.40, 64.80, FadeOut(up, left))
        self.cue(64.80, 65.80, GrowArrow(right))
        self.cue(65.80, 66.60, GrowArrow(down))
        self.cue(66.60, 67.70, Indicate(lx, color=BUILD, scale_factor=1.3))
        # 1306.9 "which of the two variables is being emphasized."
        self.cue(70.20, 71.60, Indicate(e1[0], color=BUILD, scale_factor=1.4))
        self.cue(71.80, 73.20, Indicate(e2[0], color=BUILD, scale_factor=1.4))

        self.head = head
        self.keep = SimpleNamespace(ax=ax, nx=nx, ny=ny, curve=curve, e1=e1, e2=e2)
        self.until(DURATION)
