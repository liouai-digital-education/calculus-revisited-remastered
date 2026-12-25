"""
Lecture 3, sequence 9 - From circles to graphs: a break in the curve, f is not onto.
Board 2 (right, top): dom f = [a,b], Range f = [c,d]; graph with two rising arcs, about (2.0, 1.2) to
(4.2, 2.0) and (4.2, 4.3) to (6.2, 5.6); dashed verticals at a, at the break and at b, dashed horizontals
at c and d; [dark] horizontal line at level p in the gap; labels a, b, c, d, p, y=f(x); "f is not onto".
Source: work/audio.mp3, [834.68 s, 904.44 s], target duration 69.76 s.
Times below are local: t_local = t_abs - 834.68 (faster-whisper word timestamps, work/timestamps.json).

local  | abs    | spoken cue                                                   | visual action
  2.60 | 837.28 | "Let's try to relate this"                                   | FadeOut the two diagrams
  6.90 | 841.58 | "calculus and our coordinate geometry graphing techniques"   | Create the axes
 14.90 | 849.58 | "whose domain is the closed interval from a to b"            | Write dom f = [a,b]; a, b on the x-axis
 18.90 | 853.58 | "whose range is the closed interval from c to d"             | Write Range f = [c,d]; c, d on the y-axis
 37.40 | 872.08 | "looks something like this"                                  | Create the two arcs; label y = f(x)
 41.00 | 875.68 | "the domain is from a to b"                                  | dashed verticals at a and b
 43.00 | 877.68 | "The image is from c to d"                                   | dashed horizontals at c and d
 46.50 | 881.18 | "a break in the curve over here"                             | dashed vertical; Indicate the two ends
 49.60 | 884.28 | "our function is not onto"                                   | Write "f is not onto"
 52.80 | 887.48 | "given this number p"                                        | p and its horizontal line
 55.40 | 890.08 | "between c and d"                                            | Indicate c, d
 57.60 | 892.28 | "no element of the domain that maps into p"                  | a point runs along the curve; its level
       |        |                                                              | on the y-axis jumps over p
 63.00 | 897.68 | "if there is a break in the curve"                           | Indicate the two ends
 65.20 | 899.88 | "the function is not onto"                                   | Indicate "f is not onto"
 67.20 | 901.88 | "it will not have an inverse"                                | Write "=> f has no inverse"
 69.76 | 904.44 | (start of segment 10)                                        | end

Off-board (to report): the moving point and its level on the y-axis; "f has no inverse" (spoken);
the filled and open dots at the break (the board does not say which value f takes there: the lower one
is chosen here, so that the graph is that of a function).
Slip handled: p is "in our image" (888 s); p is in the range [c,d] but is not a value of f. Nothing on
screen calls it an image.
"""

import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "assets"))
from manim import *
from charte import *

T0 = 834.68        # absolute start of the sequence in audio.mp3
DURATION = 69.76   # 904.44 - 834.68


class Lecture03Seg09(Scene):
    def until(self, t):
        """Attend jusqu'au temps local t (s), cale sur la table des reperes."""
        dt = t - self.renderer.time
        if dt > 1 / 60:
            self.wait(dt)

    def cue(self, start, end, *anims):
        self.until(start)
        self.play(*anims, run_time=end - start)

    def construct(self):
        # ---- Final state of seg08 ----
        prev = final_state(__file__, 8)
        self.add(*prev.mobjects)
        head = prev.head
        # 837.26 "Let's try to relate this as much as possible"
        self.cue(2.60, 3.10, *[FadeOut(m) for m in others(self, head)])

        # ---- The setting ----
        ax = axes([-0.6, 7.4, 1], [-0.6, 6.5, 1], 6.8, 4.45, axis_config={"include_ticks": False})
        ax.shift(np.array([0, -0.65, 0]) - ax.get_center())
        P = ax.c2p
        nx, ny = axis_names(ax)

        def on_x(tex, x):
            return formula(tex).move_to(P(x, 0) + DOWN * 0.3)

        def on_y(tex, y):
            return formula(tex).move_to(P(0, y) + LEFT * 0.32)

        # 841.02 "to the language of calculus and our coordinate geometry graphing techniques."
        self.cue(6.90, 8.90, Create(ax), FadeIn(nx), FadeIn(ny))
        dom = formula(r"\text{dom }", "f", "=[a,b]", size=F_MAIN)
        ran = formula(r"\text{Range }", "f", "=[c,d]", size=F_MAIN)
        for m in (dom, ran):
            m[1].set_color(OBJ1)
        VGroup(dom, ran).arrange(RIGHT, buff=1.0).move_to(np.array([0, 2.5, 0]))
        a, b = on_x("a", 2.0), on_x("b", 6.2)
        c, d = on_y("c", 1.2), on_y("d", 5.6)
        # 849.54 "whose domain is the closed interval from a to b"
        self.until(14.90)
        self.play(Write(dom, run_time=2.4), Succession(Wait(1.9), FadeIn(a, b, run_time=0.8)))
        # 852.98 "and whose range is the closed interval from c to d."
        self.until(18.90)
        self.play(Write(ran, run_time=2.4), Succession(Wait(1.9), FadeIn(c, d, run_time=0.8)))

        # ---- A curve with a break ----
        def f(x):
            if x <= 4.2:
                u = x - 2.0
                return 1.2 + 0.2 * u + 0.36 * u ** 2 / 4.84
            u = x - 4.2
            return 4.3 + 0.35 * u + 0.6 * u ** 2 / 4.0

        def arc(x0, x1, g):
            return ax.plot(g, x_range=[x0, x1, 0.02], color=OBJ1, stroke_width=W_CURVE)

        low = arc(2.0, 4.2, f)
        high = arc(4.2, 6.2, lambda x: f(max(x, 4.2 + 1e-9)))
        end_low = point(P(4.2, 2.0))
        end_high = Dot(P(4.2, 4.3), radius=DOT_R, color=BLACK, fill_opacity=1,
                       stroke_color=OBJ1, stroke_width=2.5).set_z_index(1)
        at_a, at_b = point(P(2.0, 1.2)), point(P(6.2, 5.6))
        name = formula("y=f(x)", color=OBJ1).next_to(at_b, RIGHT, buff=0.25)
        # 870.54 "if the graph y equals f of x looks something like this"
        self.until(37.00)
        self.play(FadeIn(at_a, run_time=0.3))
        self.play(Create(low), run_time=0.9, rate_func=linear)
        self.play(FadeIn(end_low, end_high), run_time=0.2)
        self.play(Create(high), run_time=0.9, rate_func=linear)
        self.play(FadeIn(at_b, name), run_time=0.5)
        # 874.94 "notice that the domain is from a to b."
        va, vb = guide(P(2.0, 0), P(2.0, 1.2)), guide(P(6.2, 0), P(6.2, 5.6))
        self.cue(41.00, 42.50, Create(va), Create(vb))
        # 877.62 "The image is from c to d."
        hc, hd = guide(P(0, 1.2), P(2.0, 1.2)), guide(P(0, 5.6), P(6.2, 5.6))
        self.cue(43.00, 44.80, Create(hc), Create(hd))
        # 880.32 "Notice the fact that we have a break in the curve over here"
        gap = guide(P(4.2, 0), P(4.2, 4.3))
        ends = VGroup(end_low, end_high)
        self.cue(46.30, 47.40, Create(gap))
        self.cue(47.40, 48.80, *[Indicate(e, color=BUILD, scale_factor=1.8) for e in ends])
        # 884.54 "our function is not onto."
        no_onto = Tex("$f$", " is not onto", font_size=F_BODY, color=WRONG)
        no_onto[0].set_color(OBJ1)
        no_onto.move_to(np.array([5.1, -0.4, 0]))
        self.cue(49.60, 50.90, Write(no_onto))
        # 886.40 "Namely, given this number p"
        p = on_y("p", 3.2).set_color(BUILD)
        line_p = Line(P(0, 3.2), P(6.9, 3.2), color=BUILD, stroke_width=W_BUILD)
        self.cue(52.60, 54.40, FadeIn(p), Create(line_p))
        # 890.88 "between c and d"
        self.cue(55.60, 57.10, Indicate(c, color=BUILD, scale_factor=1.4), Indicate(d, color=BUILD, scale_factor=1.4))
        # 892.66 "there is no element of the domain that maps into p."
        run = point(P(2.0, f(2.0)), BUILD).set_z_index(2)
        level = point(P(0, f(2.0)), BUILD).set_z_index(2)
        foot = point(P(2.0, 0), BUILD).set_z_index(2)

        def sweep(group, t):
            x = 2.0 + 4.2 * t
            group[0].move_to(P(x, f(x)))
            group[1].move_to(P(0, f(x)))
            group[2].move_to(P(x, 0))

        trio = VGroup(run, level, foot)
        self.cue(57.40, 57.70, FadeIn(trio))
        self.until(57.70)
        self.play(UpdateFromAlphaFunc(trio, sweep), run_time=4.4, rate_func=linear)
        self.cue(62.20, 62.60, FadeOut(trio))
        # 897.66 "if there is a break in the curve"
        self.cue(63.00, 64.60, *[Indicate(e, color=BUILD, scale_factor=1.8) for e in ends])
        # 900.06 "the function is not onto"
        self.cue(65.30, 66.50, Indicate(no_onto, color=None, scale_factor=1.1))
        # 902.06 "and hence it will not have an inverse."
        no_inv = Tex(r"$\Rightarrow$ ", "$f$", " has no inverse", font_size=F_BODY)
        no_inv[1].set_color(OBJ1)
        no_inv.move_to(np.array([5.1, -1.05, 0]))
        self.cue(67.00, 68.60, Write(no_inv))

        self.head = head
        self.keep = SimpleNamespace(ax=ax, nx=nx, ny=ny, dom=dom, ran=ran)
        self.until(DURATION)
