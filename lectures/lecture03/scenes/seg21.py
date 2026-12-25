"""
Lecture 3, sequence 21 - Principal values; y = sin x cut into pieces that are one-to-one and onto [-1, 1].
Board 6 (left): Misinterpretation versus Non-Comprehension; y=sin x from the trough at -pi/2 to the trough at
7pi/2, lines at 1, 1/2 and -1, four crosses at height 1/2, cut marks at the extrema, downward arrows from the crosses.
Source: work/audio.mp3, [2110.70 s, 2257.68 s], target duration 146.98 s.
Times below are local: t_local = t_abs - 2110.70 (faster-whisper word timestamps, work/timestamps.json).

local  | abs     | spoken cue                                                  | visual action
  1.90 | 2112.60 | "either of these two pieces separately"                     | Indicate K1, then K2 (drawing of seg20 kept)
  9.40 | 2120.10 | "which of these two halves do we use?"                      | Indicate K1, then K2
 12.60 | 2123.30 | "principal values"                                          | Write it alone
 20.10 | 2130.80 | "misinterpretation versus non-comprehension"                | Write it instead
 24.40 | 2135.10 | "If you don't understand what something means"              | Indicate Non-comprehension
 29.50 | 2140.20 | "The danger is when you think that you know"                | Indicate Misinterpretation
 35.60 | 2146.30 | "our old friend, y equals sine x"                           | axes, curve, name
 39.50 | 2150.20 | "the value of y equal to 1 half"                            | 1/2 on the y-axis
 45.70 | 2156.40 | "find the angle whose sine is 1 half"                       | Write sin^-1 1/2 = ?
 51.70 | 2162.40 | "if I draw this particular line"                            | horizontal line, then four points
 61.70 | 2172.40 | "break this down to be a union of several curves"           | cut points at the extrema
 67.00 | 2177.70 | "this curve, union this one, ..."                           | the four pieces, one by one
 78.90 | 2189.60 | "onto the range from minus 1 to 1"                          | lines at -1 and 1
 87.30 | 2198.00 | "they're 1 to 1 and onto"                                   | Write it
 88.60 | 2199.30 | "Every value of y between minus 1 and 1 is taken on"        | a level sweeps [-1, 1], one point per piece
102.80 | 2213.50 | "take this particular one"                                  | the piece through the origin alone
105.10 | 2215.80 | "or this particular piece"                                  | the third piece alone
119.10 | 2229.80 | "let's always agree that this is the little piece"          | the piece from -90 to 90 degrees
127.80 | 2238.50 | "Unless you make such a restriction"                        | whole curve: from 1/2, four angles
132.80 | 2243.50 | "for an inverse function to exist"                          | only the agreed piece again
138.10 | 2248.80 | "go from the value in the image to the value in the domain" | one path from 1/2 back to the x-axis
146.98 | 2257.68 | (start of segment 22)                                       | end

Slip handled: none in this sequence; the candidates are angles on the x-axis. "whose sign" is a whisper error.
Off-board (to report): "Principal values", "one-to-one and onto [-1, 1]" (spoken), sin^-1 1/2 = ? (board 3, recalled
here), -90 and 90 degrees (spoken at 1209 s, not repeated here), the sweeping level, the colours of the pieces.
The board's arrows go down to the line y = -1; here they stop on the x-axis, where the angles are.
"""

import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "assets"))
from manim import *
from charte import *

T0 = 2110.70       # absolute start of the sequence in audio.mp3
DURATION = 146.98  # 2257.68 - 2110.70

CUTS = [-90, 90, 270, 450, 630]


class Lecture03Seg21(Scene):
    def until(self, t):
        """Attend jusqu'au temps local t (s), cale sur la table des reperes."""
        dt = t - self.renderer.time
        if dt > 1 / 60:
            self.wait(dt)

    def cue(self, start, end, *anims):
        self.until(start)
        self.play(*anims, run_time=end - start)

    def construct(self):
        # ---- Final state of seg20 ----
        prev = final_state(__file__, 20)
        self.add(*prev.mobjects)
        head, k = prev.head, prev.keep

        def show(curve, name, color):
            return (Indicate(curve, color=INK, scale_factor=1), Indicate(name, color=color, scale_factor=1.08))

        # 2112.60 "either of these two pieces separately"
        self.cue(1.90, 3.10, *show(k.k1, k.m1, OBJ1))
        self.cue(3.20, 4.40, *show(k.k2, k.m2, BUILD))
        # 2120.10 "which of these two halves do we use?"
        self.cue(9.00, 10.00, *show(k.k1, k.m1, OBJ1))
        self.cue(10.10, 11.10, *show(k.k2, k.m2, BUILD))

        # ---- Principal values ----
        self.cue(11.80, 12.40, *[FadeOut(m) for m in others(self, head)])
        pv = Tex("Principal values", font_size=F_MAIN).move_to(np.array([0, 0.2, 0]))
        self.cue(12.60, 14.10, Write(pv))
        # 2130.78 "It's called misinterpretation versus non-comprehension."
        self.cue(19.40, 19.90, FadeOut(pv))
        cl = VGroup(*[Tex(s, font_size=F_MAIN) for s in ("Misinterpretation", "versus", "Non-comprehension")])
        cl.arrange(DOWN, buff=0.4).move_to(np.array([0, 0.2, 0]))
        self.cue(20.20, 21.60, Write(cl[0]))
        self.cue(21.60, 22.20, Write(cl[1]))
        self.cue(22.30, 23.90, Write(cl[2]))
        self.cue(24.60, 26.80, Indicate(cl[2], color=INK, scale_factor=1.15))
        self.cue(29.80, 32.00, Indicate(cl[0], color=WRONG, scale_factor=1.15))
        self.cue(34.40, 35.00, FadeOut(cl))

        # ---- y = sin x ----
        ax = axes([-130, 675, 90], [-1.45, 1.55, 1], 11.4, 4.1, axis_config={"include_ticks": False})
        ax.shift(np.array([0, -0.6, 0]) - ax.get_center())
        S = ax.c2p

        def sine(a, b, color=INK):
            return ax.plot(lambda x: np.sin(x * DEGREES), x_range=[a, b, 1], color=color, stroke_width=W_CURVE)

        # 2146.28 "Let's go back to our old friend, y equals sine x."
        names = VGroup(*axis_names(ax))
        wave = sine(-90, 630)
        ln = formula(r"y=\sin x").move_to(S(270, 1.3))
        self.cue(35.10, 36.20, Create(ax), FadeIn(names))
        self.cue(36.20, 38.20, Create(wave, rate_func=linear), FadeIn(ln))
        # 2150.18 "Let's pick the value of y equal to 1 half, say."
        start = point(S(0, 0.5), INK)
        half = formula(r"\tfrac{1}{2}", size=F_LABEL).move_to(S(0, 0.5) + np.array([-0.28, 0.12, 0]))
        self.cue(39.80, 41.60, FadeIn(start, scale=2), FadeIn(half))
        # 2156.88 "find the angle whose sine is 1 half."
        ask = formula(r"\sin^{-1}", r"\tfrac{1}{2}", r"=\ ", "?", size=F_MAIN).move_to(np.array([0, 2.4, 0]))
        self.cue(45.80, 48.40, Write(ask))
        # 2162.38 "if I draw this particular line, I can find all sorts of candidates."
        level = Line(S(0, 0.5), S(630, 0.5), color=BUILD, stroke_width=W_BUILD)
        A = [30, 150, 390, 510]
        dots = VGroup(*[point(S(a, 0.5), BUILD) for a in A])
        self.cue(51.70, 53.10, Create(level))
        self.cue(53.30, 55.80, LaggedStart(*[FadeIn(d, scale=2) for d in dots], lag_ratio=0.5))

        # ---- Four pieces ----
        # 2172.38 "We'll break this down to be a union of several curves."
        self.cue(59.40, 60.00, FadeOut(ask, level, dots, start, half))
        cuts = VGroup(*[Line(S(a, np.sin(a * DEGREES)) + DOWN * 0.16, S(a, np.sin(a * DEGREES)) + UP * 0.16,
                             color=INK, stroke_width=3) for a in CUTS])
        self.cue(62.60, 65.60, LaggedStart(*[Create(m) for m in cuts], lag_ratio=0.4))
        # 2177.68 "it'll be this curve, union this one, union this one, union this one, et cetera."
        pieces = VGroup(*[sine(a, b, col) for a, b, col in zip(CUTS, CUTS[1:], (OBJ1, BUILD, OBJ1, BUILD))])
        for i, t in enumerate((67.10, 68.70, 70.20, 71.40)):
            self.cue(t, t + 1.0, Create(pieces[i]))
        self.remove(wave)
        # 2189.58 "They are onto the range from minus 1 to 1"
        edges = VGroup(*[guide(S(-90, s), S(630, s)) for s in (-1, 1)])
        l_1 = formula("-1", size=F_LABEL).move_to(S(0, -1) + np.array([0.3, -0.24, 0]))
        l1 = formula("1", size=F_LABEL).move_to(S(0, 1) + np.array([-0.2, 0.24, 0]))
        self.bring_to_back(edges)
        self.remove(edges)
        self.cue(79.60, 81.00, Create(edges[0]), FadeIn(l_1))
        self.cue(81.10, 82.30, Create(edges[1]), FadeIn(l1))
        # 2197.98 "they're 1 to 1 and onto."
        say = Tex("Each piece is one-to-one and onto $[-1,1]$.", font_size=F_BODY).move_to(np.array([0, 2.4, 0]))
        self.cue(85.20, 88.40, Write(say))
        # 2199.98 "Every value of y between minus 1 and 1 is taken on along each of these pieces"
        h = ValueTracker(-1)

        def sweep():
            v = h.get_value()
            a = np.degrees(np.arcsin(np.clip(v, -1, 1)))
            return VGroup(Line(S(-90, v), S(630, v), color=INK, stroke_width=W_BUILD),
                          *[point(S(x, v), INK) for x in (a, 180 - a, 360 + a, 540 - a)])

        moving = always_redraw(sweep)
        self.cue(89.00, 89.60, FadeIn(moving))
        self.cue(89.80, 93.60, h.animate.set_value(1))
        self.cue(94.60, 98.40, h.animate.set_value(-1))
        moving.clear_updaters()
        self.cue(98.70, 99.30, FadeOut(moving, say))
        # 2213.48 "whether you take this particular one, or whether you take this particular piece."
        LOW = 0.22

        def focus(j):
            return [p.animate.set_stroke(opacity=1 if j is None or i == j else LOW) for i, p in enumerate(pieces)]

        self.cue(102.90, 103.80, *focus(0))
        self.cue(105.50, 106.40, *focus(2))
        self.cue(109.60, 110.40, *focus(None))
        # 2229.78 "let's always agree that this is the little piece of the curve that we're talking about"
        self.cue(119.40, 120.60, *focus(0))
        ends = VGroup(guide(S(-90, 0), S(-90, -1), INK), guide(S(90, 0), S(90, 1), INK),
                      formula(r"-90^\circ", size=F_LABEL).move_to(S(-90, 0) + UP * 0.25),
                      formula(r"90^\circ", size=F_LABEL).move_to(S(90, 0) + DOWN * 0.25))
        self.cue(121.00, 122.20, FadeIn(ends))
        # 2238.48 "Unless you make such a restriction, we cannot talk about inverse functions."
        self.cue(126.90, 127.60, FadeOut(ends), *focus(None))

        def arrow(a, b):
            return Arrow(a, b, buff=0, color=INK, stroke_width=W_BUILD, tip_length=TIP,
                         max_tip_length_to_length_ratio=1, max_stroke_width_to_length_ratio=100)

        level = Line(S(0, 0.5), S(510, 0.5), color=INK, stroke_width=W_BUILD)
        start = point(S(0, 0.5), INK)
        dots = VGroup(*[point(S(a, 0.5), INK) for a in A])
        downs = VGroup(*[arrow(S(a, 0.5), S(a, 0)) for a in A])
        self.cue(127.80, 128.40, FadeIn(start), FadeIn(half))
        self.cue(128.40, 129.60, Create(level), FadeIn(dots))
        self.cue(129.70, 130.90, *[GrowArrow(a) for a in downs])
        # 2243.48 "for an inverse function to exist, we must be able to back map."
        self.cue(132.80, 134.40, FadeOut(level, dots, downs), *focus(0), FadeIn(ends))
        # 2248.78 "go from the value in the image to the value in the domain without any danger"
        self.cue(136.00, 137.00, Indicate(start, color=INK, scale_factor=2))
        self.cue(139.00, 140.20, Create(Line(S(0, 0.5), S(30, 0.5), color=INK, stroke_width=W_BUILD)))
        self.cue(140.20, 140.60, FadeIn(point(S(30, 0.5), INK), scale=2))
        self.cue(140.80, 142.20, GrowArrow(arrow(S(30, 0.5), S(30, 0))))

        self.head = head
        self.keep = SimpleNamespace()
        self.until(DURATION)
