"""
Lecture 3, sequence 10 - The curve doubles back, f is not one-to-one; conclusion: always rising or
always falling.
Board 2 (right, middle): graph from about (0.6, 0.9) = (a,c) up to a maximum of height d at (4.2, 4.5),
down to (6.4, 3.1) at x = b; [dark] horizontal line at level q cutting the curve above x1 and x2;
f(x1)=f(x2), x1 != x2; "f is not 1-1". Below: axes with a single rising arc, y=f(x).
Source: work/audio.mp3, [904.44 s, 992.42 s], target duration 87.98 s.
Times below are local: t_local = t_abs - 904.44 (faster-whisper word timestamps, work/timestamps.json).

local  | abs    | spoken cue                                                   | visual action
  0.10 | 904.54 | "Now suppose there is no break in the curve"                 | the broken curve leaves, axes stay
  6.30 | 910.74 | "it comes up and doubles back"                               | Create the curve, then a, b, c, d
 10.40 | 914.84 | "the function will not be one-to-one"                        | Write "f is not one-to-one"
 13.90 | 918.34 | "Pick any part where the curve doubles back"                 | highlight the top of the curve
 17.00 | 921.44 | "Pick a point like this in that range"                       | point on the y-axis
 20.30 | 924.74 | "Call that point q"                                          | Write q
 23.00 | 927.44 | "q is in the proper range of f"                              | Indicate c, d
 26.80 | 931.24 | "y equals f of x"                                            | Indicate y = f(x)
 30.90 | 935.34 | "given the y value of q, are there any x values"             | horizontal line at level q
 39.20 | 943.64 | "there are more than one"                                    | the two points of the curve at level q
 43.00 | 947.44 | "f of x1"                                                    | dashed vertical, x1
 44.70 | 949.14 | "and f of x2"                                                | dashed vertical, x2
 48.60 | 953.04 | "f of x1 equals f of x2"                                     | Write f(x1) = f(x2)
 52.00 | 956.44 | "Even though x1 is unequal to x2"                            | Write x1 != x2
 57.40 | 961.84 | "function is not one-to-one"                                 | Indicate "f is not one-to-one"
 61.30 | 965.74 | "doesn't have a well-defined inverse function"               | Write "=> f has no inverse"
 64.70 | 969.14 | "putting these two cases together"                           | both curves side by side
 67.90 | 972.34 | "for the function to be onto"                                | "f is not onto"
 70.00 | 974.44 | "for the function to be one-to-one"                          | "f is not one-to-one"
 73.30 | 977.74 | "our curve is unbroken"                                      | curves leave; Write "Unbroken curve:"
 77.70 | 982.14 | "have an inverse function"                                   | Write "f has an inverse"
 82.20 | 986.64 | "always be rising"                                           | rising curve on the left
 84.00 | 988.44 | "or always be falling"                                       | falling curve on the right
 86.60 | 991.04 | "it can't have a break in it"                                | gold box
 87.98 | 992.42 | (start of segment 11)                                        | end

Off-board (to report): the always-falling curve and the boxed conclusion (spoken); "f has no inverse"
(spoken); the highlight of the top of the curve; the two cases shown side by side.
Slip handled: "map into q under y" (939 s) means under f; nothing on screen repeats it.
"one-to-one" is written in full (board: 1-1).
"""

import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "assets"))
from manim import *
from charte import *

T0 = 904.44        # absolute start of the sequence in audio.mp3
DURATION = 87.98   # 992.42 - 904.44


def hump(x):
    """Courbe du tableau : monte de (0.6, 0.9) a (4.2, 4.5), redescend a (6.4, 3.1)."""
    return 4.5 - 3.6 * ((4.2 - x) / 3.6) ** 2 if x < 4.2 else 4.5 - 1.4 * ((x - 4.2) / 2.2) ** 2


class Lecture03Seg10(Scene):
    def until(self, t):
        """Attend jusqu'au temps local t (s), cale sur la table des reperes."""
        dt = t - self.renderer.time
        if dt > 1 / 60:
            self.wait(dt)

    def cue(self, start, end, *anims):
        self.until(start)
        self.play(*anims, run_time=end - start)

    def construct(self):
        # ---- Final state of seg09 ----
        prev = final_state(__file__, 9)
        self.add(*prev.mobjects)
        head, k = prev.head, prev.keep
        ax, nx, ny, dom, ran = k.ax, k.nx, k.ny, k.dom, k.ran
        P = ax.c2p
        self.cue(0.10, 0.60, *[FadeOut(m) for m in others(self, head, ax, nx, ny, dom, ran)])

        def on_x(tex, x):
            return formula(tex).move_to(P(x, 0) + DOWN * 0.3)

        def on_y(tex, y):
            return formula(tex).move_to(P(0, y) + LEFT * 0.32)

        def plot(axis, g, x0, x1, color=OBJ1):
            return axis.plot(g, x_range=[x0, x1, 0.02], color=color, stroke_width=W_CURVE)

        def about_f(before, after, color, y):
            m = Tex(*([before] if before else []), "$f$", after, font_size=F_BODY, color=color)
            m[-2].set_color(OBJ1)
            return m.move_to(np.array([5.3, y, 0]))

        # ---- The curve doubles back ----
        curve = plot(ax, hump, 0.6, 6.4)
        ends = VGroup(point(P(0.6, 0.9)), point(P(6.4, 3.1)))
        a, b, c, d = on_x("a", 0.6), on_x("b", 6.4), on_y("c", 0.9), on_y("d", 4.5)
        name = formula("y=f(x)", color=OBJ1).move_to(P(6.1, 5.0))
        guides = VGroup(guide(P(0.6, 0), P(0.6, 0.9)), guide(P(6.4, 0), P(6.4, 3.1)),
                        guide(P(0, 0.9), P(0.6, 0.9)), guide(P(0, 4.5), P(4.2, 4.5)))
        # 910.84 "See, it comes up and doubles back."
        self.until(6.10)
        self.play(FadeIn(ends[0]), run_time=0.2)
        self.play(Create(curve), run_time=2.3, rate_func=linear)
        self.play(FadeIn(ends[1], name, a, b, c, d, guides), run_time=0.8)
        # 914.02 "the function will not be one-to-one."
        no_one = about_f("", " is not one-to-one", WRONG, -0.85)
        self.cue(10.60, 12.20, Write(no_one))
        # 918.36 "Pick any part where the curve doubles back."
        top = plot(ax, hump, 2.2, 6.1, BUILD)
        self.cue(14.00, 15.20, Create(top))
        self.cue(15.90, 16.50, FadeOut(top))
        # 921.42 "Pick a point like this in that range."
        yq = 3.8
        x1 = 4.2 - 3.6 * np.sqrt((4.5 - yq) / 3.6)
        x2 = 4.2 + 2.2 * np.sqrt((4.5 - yq) / 1.4)
        pq = point(P(0, yq), BUILD)
        self.cue(17.00, 17.80, FadeIn(pq, scale=2))
        # 924.98 "Call that point q."
        q = on_y("q", yq).set_color(BUILD)
        self.cue(20.30, 21.20, Write(q))
        # 926.66 "Notice that q is in the proper range of f now."
        self.cue(23.10, 24.90, Indicate(c, color=BUILD, scale_factor=1.15), Indicate(d, color=BUILD, scale_factor=1.15))
        # 931.06 "See, y equals f of x."
        self.cue(26.70, 28.10, Indicate(name, color=OBJ1, scale_factor=1.15))
        # 934.92 "given the y value of q, are there any x values that map into q"
        line_q = Line(P(0, yq), P(7.0, yq), color=BUILD, stroke_width=W_BUILD)
        self.cue(30.90, 33.40, Create(line_q))
        # 942.18 "yes, there are. In fact, there are more than one."
        h1, h2 = point(P(x1, yq), BUILD), point(P(x2, yq), BUILD)
        self.cue(39.20, 41.00, LaggedStart(FadeIn(h1, scale=2), FadeIn(h2, scale=2), lag_ratio=0.8))
        # 946.38 "both f of x1 and f of x2 equal q."
        l1, l2 = on_x("x_1", x1), on_x("x_2", x2)
        g1, g2 = guide(P(x1, yq), P(x1, 0), BUILD), guide(P(x2, yq), P(x2, 0), BUILD)
        self.cue(43.00, 44.40, Create(g1), FadeIn(l1))
        self.cue(44.60, 46.00, Create(g2), FadeIn(l2))
        # 953.70 "f of x1 equals f of x2."
        eq = formula("f", "(x_1)=", "f", "(x_2)").move_to(np.array([5.3, 0.45, 0]))
        eq[0].set_color(OBJ1)
        eq[2].set_color(OBJ1)
        self.cue(48.60, 51.20, Write(eq))
        # 956.34 "Even though x1 is unequal to x2"
        neq = formula(r"x_1\neq x_2").move_to(np.array([5.3, -0.15, 0]))
        self.cue(52.00, 54.80, Write(neq))
        # 961.24 "that means that this function is not one-to-one."
        self.cue(57.30, 58.90, Indicate(no_one, color=None, scale_factor=1.1))
        # 965.92 "doesn't have a well-defined inverse function."
        no_inv = about_f(r"$\Rightarrow$ ", " has no inverse", INK, -1.5)
        self.cue(61.30, 63.20, Write(no_inv))

        # ---- The two cases together ----
        def small(cx):
            s = axes([-0.6, 7.4, 1], [-0.6, 6.5, 1], 4.9, 3.2, axis_config={"include_ticks": False})
            s.shift(np.array([cx, -0.3, 0]) - s.get_center())
            return s, VGroup(*axis_names(s))

        axl, nl = small(-3.3)
        axr, nr = small(3.3)
        hump_r = plot(axr, hump, 0.6, 6.4)
        lower = plot(axl, lambda x: 1.2 + 0.2 * (x - 2) + 0.0744 * (x - 2) ** 2, 2.0, 4.2)
        upper = plot(axl, lambda x: 4.3 + 0.35 * (x - 4.2) + 0.15 * (x - 4.2) ** 2, 4.2, 6.2)
        e_low = point(axl.c2p(4.2, 2.0))
        e_high = Dot(axl.c2p(4.2, 4.3), radius=DOT_R, color=BLACK, fill_opacity=1,
                     stroke_color=OBJ1, stroke_width=2.5).set_z_index(1)
        broken = VGroup(lower, upper, e_low, e_high)
        # 969.06 "Well, putting these two cases together"
        self.cue(64.60, 65.10, *[FadeOut(m) for m in others(self, head, ax, curve)])
        self.cue(65.10, 66.50, ReplacementTransform(ax, axr), ReplacementTransform(curve, hump_r))
        self.cue(66.50, 67.50, FadeIn(axl, nl, nr, broken))

        def under(m, cx):
            return m.move_to(np.array([cx, -2.4, 0]))

        # 972.24 "for the function to be onto, ... for the function to be one-to-one"
        cap_l = under(about_f("", " is not onto", WRONG, 0), -3.3)
        cap_r = under(about_f("", " is not one-to-one", WRONG, 0), 3.3)
        self.cue(67.90, 69.10, Write(cap_l))
        self.cue(70.00, 71.40, Write(cap_r))

        # ---- Conclusion ----
        # 976.98 "that if our curve is unbroken"
        res = Tex("Unbroken curve:", " $f$", " has an inverse", r" $\Rightarrow$ ",
                  "always rising", " or always falling", font_size=F_SECTION)
        res[1].set_color(OBJ1)
        res.move_to(np.array([0, 2.4, 0]))
        self.cue(72.70, 73.20, FadeOut(broken, hump_r, cap_l, cap_r))
        self.cue(73.20, 74.80, Write(res[0]))
        # 981.20 "way our function can have an inverse function is that"
        self.cue(77.70, 80.00, Write(res[1:3]))
        # 985.48 "the curve must either always be rising"
        rise = plot(axl, lambda x: 1.0 + 0.3 * (x - 1) + 0.13 * (x - 1) ** 2, 1.0, 6.2)
        fall = plot(axr, lambda x: 1.0 + 0.3 * (6.2 - x) + 0.13 * (6.2 - x) ** 2, 1.0, 6.2)
        self.cue(81.80, 83.80, Write(res[3:5]), Create(rise))
        # 988.60 "or always be falling"
        self.cue(84.00, 85.80, Write(res[5]), Create(fall))
        # 990.82 "it can't have a break in it."
        box = boxed(res)
        self.cue(86.20, 87.10, Create(box))

        self.head = head
        self.keep = SimpleNamespace(axl=axl, axr=axr, nl=nl, nr=nr, rise=rise, fall=fall)
        self.until(DURATION)
