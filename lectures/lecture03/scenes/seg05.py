"""
Lecture 3, sequence 5 - The f-machine, run backwards; the name of the input does not matter.
Board 1 (right): one box, two directions. Left to right: input x, "f-machine", output 2x-7.
Right to left [dark chalk]: y, "f^-1 machine", (y+7)/2; then, added live, x under y and (x+7)/2.
Source: work/audio.mp3, [352.48 s, 441.40 s], target duration 88.92 s.
Times below are local: t_local = t_abs - 352.48 (faster-whisper word timestamps, work/timestamps.json).

local  | abs    | spoken cue                                                   | visual action
  0.10 | 352.58 | "In terms of our function machine idea"                      | FadeOut the content of seg04
  3.90 | 356.38 | "we may visualize the f machine"                             | Create box, "f-machine"
  6.30 | 358.78 | "whereby the input is x"                                     | left arrow, "input", x
  8.60 | 361.08 | "and the output will be twice x minus 7."                    | dot crosses; right arrow, "output", 2x-7
 13.20 | 365.68 | "always be twice the input minus 7."                         | Indicate x, then 2x-7
 17.90 | 370.38 | "suppose we reverse the roles of the output and the input."  | blue arrows and labels leave, green arrows
       |        |                                                              | grow the other way
 23.40 | 375.88 | "now we let the input be y"                                  | "input", y on the right
 27.60 | 380.08 | "what will the output be?"                                   | "output" on the left
 33.90 | 386.38 | "now the f inverse machine"                                  | f-machine -> f^-1-machine
 36.60 | 389.08 | "The input is y"                                             | Indicate y; dot enters from the right
 38.70 | 391.18 | "the output is y plus 7 over 2."                             | (y+7)/2 on the left
 53.20 | 405.68 | "always wanting to call the input x and the output y"        | Indicate "input", "output"
 60.20 | 412.68 | "x is always the horizontal axis"                            | machine leaves; x-axis
 63.26 | 415.74 | "y the vertical axis"                                        | y-axis
 69.20 | 421.68 | "the input along the x-axis"                                 | "input" along the x-axis
 71.20 | 423.68 | "the output along the y-axis"                                | "output" along the y-axis
 73.02 | 425.50 | "then the question is"                                       | axes leave, machine returns
 75.20 | 427.68 | "could we have called this x"                                | y -> x
 76.80 | 429.28 | "and called this x plus 7 over 2?"                           | (y+7)/2 -> (x+7)/2
 83.90 | 436.38 | "the name of the input"                                      | Indicate x
 86.40 | 438.88 | "how the machine behaves."                                   | dot runs through the machine again
 88.92 | 441.40 | (start of segment 06)                                        | end

Off-board (to report): the pair of axes with "input"/"output" (spoken), the moving dot, the word
"input"/"output" on the inverse machine (spoken). The board keeps both directions on one box and writes
x and (x+7)/2 under y and (y+7)/2; here each direction, then each name, replaces the previous one.
"""

import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "assets"))
from manim import *
from charte import *

T0 = 352.48        # absolute start of the sequence in audio.mp3
DURATION = 88.92   # 441.40 - 352.48


class Lecture03Seg05(Scene):
    def until(self, t):
        """Attend jusqu'au temps local t (s), cale sur la table des reperes."""
        dt = t - self.renderer.time
        if dt > 1 / 60:
            self.wait(dt)

    def cue(self, start, end, *anims):
        self.until(start)
        self.play(*anims, run_time=end - start)

    def construct(self):
        # ---- Final state of seg04 ----
        prev = final_state(__file__, 4)
        self.add(*prev.mobjects)
        head = prev.head
        self.cue(0.10, 0.60, *[FadeOut(m) for m in others(self, head)])

        # ---- The f-machine ----
        W, H, A, y0 = 4.2, 2.2, 2.6, 0.1        # box, arrow length, height
        xin, xout = W / 2 + A, W / 2 + 0.08     # outer and inner ends of the arrows
        P = lambda x: np.array([x, y0, 0])
        box = Rectangle(width=W, height=H, color=INK, stroke_width=W_CURVE).move_to(P(0))

        def arrow(a, b, color):
            return Arrow(P(a), P(b), buff=0, color=color, stroke_width=5, tip_length=0.25)

        def above(m, side):
            return m.move_to(np.array([side * (W / 2 + A / 2), 0, 0])).set_y(y0 + 0.3 + m.height / 2)

        def below(text, side):
            m = body(text, MUTED).move_to(np.array([side * (W / 2 + A / 2), 0, 0]))
            return m.shift(UP * (y0 - 0.55 - m[0][0].get_center()[1]))

        def dot(x, color):
            return Dot(P(x), radius=0.12, color=color)

        def through(a, b, color, seconds):
            """Un point entre dans la machine (il y disparait) et ressort de l'autre cote."""
            s = 1 if b > a else -1
            stops = (0, 0.1, 0.42, 0.47, 0.53, 0.58, 0.9, 1)
            xs = (a, a, -s * xout, -s * xout, s * xout, s * xout, b, b)
            alphas = (0, 1, 1, 0, 0, 1, 1, 0)

            def step(d, t):
                d.move_to(P(np.interp(t, stops, xs))).set_opacity(np.interp(t, stops, alphas))

            return UpdateFromAlphaFunc(dot(a, color).set_opacity(0), step, run_time=seconds, rate_func=linear)

        name = Tex("$f$", "-machine", font_size=F_MAIN).move_to(P(0))
        name[0].set_color(OBJ1)
        in_f, out_f = arrow(-xin, -xout, OBJ1), arrow(xout, xin, OBJ1)
        w_in, w_out = below("input", -1), below("output", 1)
        lx, l2x = above(formula("x", size=F_MAIN), -1), above(formula("2x-7", size=F_MAIN), 1)
        # 356.38 "we may visualize the f machine"
        self.cue(3.90, 5.60, Create(box), Write(name))
        # 358.78 "whereby the input is x"
        self.cue(6.30, 7.80, GrowArrow(in_f), FadeIn(w_in), Write(lx))
        # 361.08 "and the output will be twice x minus 7."
        self.until(8.60)
        self.play(GrowArrow(out_f, run_time=0.8), FadeIn(w_out, run_time=0.8),
                  through(-xin, xin, OBJ1, 2.4),
                  Succession(Wait(1.0), Write(l2x, run_time=1.4)))
        # 365.68 "always be twice the input minus 7."
        self.cue(13.00, 15.00, LaggedStart(Indicate(lx, color=OBJ1, scale_factor=1.25),
                                           Indicate(l2x, color=OBJ1, scale_factor=1.15), lag_ratio=0.5))

        # ---- Run backwards ----
        in_g, out_g = arrow(xin, xout, OBJ2), arrow(-xout, -xin, OBJ2)
        g_in, g_out = below("input", 1), below("output", -1)
        ly = above(formula("y", size=F_MAIN), 1)
        ly7 = above(formula(r"\frac{y+7}{2}", size=F_MAIN), -1)
        # 370.38 "suppose we reverse the roles of the output and the input."
        self.cue(17.90, 18.60, *[FadeOut(m) for m in (in_f, out_f, w_in, w_out, lx, l2x)])
        self.cue(18.70, 21.20, LaggedStart(GrowArrow(in_g), GrowArrow(out_g), lag_ratio=0.8))
        # 375.88 "now we let the input be y"
        self.cue(23.40, 25.90, LaggedStart(FadeIn(g_in), Write(ly), lag_ratio=0.8))
        # 380.08 "what will the output be?"
        self.cue(27.60, 28.90, FadeIn(g_out))
        name2 = Tex("$f^{-1}$", "-machine", font_size=F_MAIN).move_to(P(0))
        name2[0].set_color(OBJ2)
        # 386.38 "now the f inverse machine"
        self.cue(33.90, 35.40, Succession(FadeOut(name[0]), FadeIn(name2[0])),
                 ReplacementTransform(name[1], name2[1]))
        # 389.08 "The input is y, the output is y plus 7 over 2."
        self.until(36.60)
        self.play(through(xin, -xin, OBJ2, 3.4), Indicate(ly, color=OBJ2, scale_factor=1.25, run_time=1.2),
                  Succession(Wait(2.1), Write(ly7, run_time=1.7)))

        # ---- Input x, output y: the axes ----
        # 405.68 "always wanting to call the input x and the output y"
        self.cue(53.20, 56.00, LaggedStart(Indicate(g_in, color=INK, scale_factor=1.25),
                                           Indicate(g_out, color=INK, scale_factor=1.25), lag_ratio=0.8))
        machine = VGroup(box, name2, in_g, out_g, g_in, g_out, ly, ly7)
        self.cue(59.90, 60.50, FadeOut(machine))
        ax = axes([-1, 5, 1], [-1, 4, 1], 6.0, 4.2, axis_config={"include_ticks": False})
        ax.shift(np.array([0, 0.05, 0]) - ax.get_center())
        nx, ny = axis_names(ax)
        # 412.68 "x is always the horizontal axis"
        self.cue(60.70, 62.70, Create(ax.x_axis), FadeIn(nx))
        # 415.74 "y the vertical axis"
        self.cue(63.26, 64.96, Create(ax.y_axis), FadeIn(ny))
        a_in = body("input").next_to(ax.c2p(2.2, 0), DOWN, buff=0.3)
        a_out = body("output").next_to(ax.c2p(0, 2), LEFT, buff=0.3)
        # 421.68 "the input along the x-axis"
        self.cue(69.20, 70.40, Write(a_in))
        # 423.68 "the output along the y-axis"
        self.cue(71.20, 72.40, Write(a_out))

        # ---- Another name for the input ----
        # 425.50 "then the question is"
        self.cue(73.02, 73.52, FadeOut(ax, nx, ny, a_in, a_out))
        self.cue(73.60, 74.40, FadeIn(machine))
        rx = above(formula("x", size=F_MAIN), 1)
        rx7 = above(formula(r"\frac{x+7}{2}", size=F_MAIN), -1)
        # 427.68 "could we have called this x"
        self.cue(75.20, 76.20, Succession(FadeOut(ly), FadeIn(rx)))
        # 429.28 "and called this x plus 7 over 2?"
        self.cue(76.80, 78.60, Succession(FadeOut(ly7[0][0]), FadeIn(rx7[0][0])),
                 ReplacementTransform(ly7[0][1:], rx7[0][1:]))
        # 436.38 "the name of the input"
        self.cue(83.90, 85.30, Indicate(rx, color=OBJ2, scale_factor=1.3))
        # 438.88 "should not affect how the machine behaves."
        self.until(86.10)
        self.play(through(xin, -xin, OBJ2, 2.5))

        self.head = head
        self.keep = SimpleNamespace()
        self.until(DURATION)
