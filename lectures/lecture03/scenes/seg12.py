"""
Lecture 3, sequence 12 - A multivalued curve as a union of single-valued curves.
Board 3 (left, top): S-shaped curve y=f(x): C, from about (0.6, 0.7) to a vertical tangent at (6.1, 2.2),
back to a second one at (0.9, 3.8), then to (7.1, 5.3); C = C1 u C2 u C3; [dark] labels C1, C2, C3 and
short cut marks at the two tangent points.
Source: work/audio.mp3, [1061.24 s, 1125.04 s], target duration 63.80 s.
Times below are local: t_local = t_abs - 1061.24 (faster-whisper word timestamps, work/timestamps.json).

local  | abs     | spoken cue                                                  | visual action
  0.10 | 1061.34 | "Well, again, let's continue"                               | the data leave, the axes stay
  5.80 | 1067.04 | "this comes up with our whole idea of why do we"            | a single-valued, rising curve
 18.60 | 1079.84 | "always stick to single-valued functions"                   | a vertical line meets it once
 22.30 | 1083.54 | "do away with multivalued functions"                        | S-shaped curve instead; it is met three times
 26.60 | 1087.84 | "a smooth curve"                                            | the line leaves
 27.70 | 1088.94 | "always break down a multivalued function into a union"     | Write the whole sentence, left to right
 34.40 | 1095.64 | "the curve c here as being y equals f of x"                 | Write C: y = f(x)
 37.90 | 1099.14 | "which plots like this"                                     | a point runs along the curve
 41.00 | 1102.24 | "the points at which I have vertical tangents"              | the two points, dashed tangents
 44.30 | 1105.54 | "break the curve up at those particular points"             | the three pieces come apart
 48.20 | 1109.44 | "c1, c2, and c3"                                            | Write C1, C2, C3
 50.80 | 1112.04 | "c is the union of c1, c2, and c3"                          | Write C = C1 u C2 u C3
 56.00 | 1117.24 | "each of the curves, c1, c2, and c3"                        | Indicate C1, C2, C3
 59.20 | 1120.44 | "are either always rising"                                  | points run up C1 and C3
 61.30 | 1122.54 | "or always falling"                                         | a point runs down C2
 63.80 | 1125.04 | (start of segment 13)                                       | end

Off-board (to report): the line "Multivalued function = union of single-valued functions" (spoken), the
single-valued rising curve and the vertical line meeting the curves once, then three times, the dashed tangents, the separation of the pieces and the
moving points (the board only has cut marks and hatch marks on C1 and C3).
"""

import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "assets"))
from manim import *
from charte import *

T0 = 1061.24       # absolute start of the sequence in audio.mp3
DURATION = 63.80   # 1125.04 - 1061.24

# Pieces of the curve, x as a function of y: (y0, y1, x0, slope at y0, x1, slope at y1), slopes per piece
PIECES = [(0.7, 2.2, 0.6, 3.0, 6.1, 0.0), (2.2, 3.8, 6.1, 0.0, 0.9, 0.0), (3.8, 5.3, 0.9, 0.0, 7.1, 5.1)]


def piece_at(i, t):
    """Point (x, y) du morceau i pour t dans [0, 1] (cubique de Hermite, tangentes verticales aux coupures)."""
    y0, y1, x0, m0, x1, m1 = PIECES[i]
    x = ((2 * t ** 3 - 3 * t ** 2 + 1) * x0 + (t ** 3 - 2 * t ** 2 + t) * m0
         + (3 * t ** 2 - 2 * t ** 3) * x1 + (t ** 3 - t ** 2) * m1)
    return x, y0 + (y1 - y0) * t


def t_at(i, x):
    """Parametre du point d'abscisse x sur le morceau i (dichotomie)."""
    lo, hi = 0.0, 1.0
    up = piece_at(i, 1)[0] > piece_at(i, 0)[0]
    for _ in range(50):
        mid = (lo + hi) / 2
        if (piece_at(i, mid)[0] < x) == up:
            lo = mid
        else:
            hi = mid
    return lo


class Lecture03Seg12(Scene):
    def until(self, t):
        """Attend jusqu'au temps local t (s), cale sur la table des reperes."""
        dt = t - self.renderer.time
        if dt > 1 / 60:
            self.wait(dt)

    def cue(self, start, end, *anims):
        self.until(start)
        self.play(*anims, run_time=end - start)

    def construct(self):
        # ---- Final state of seg11 ----
        prev = final_state(__file__, 11)
        self.add(*prev.mobjects)
        head, k = prev.head, prev.keep
        self.cue(0.10, 0.60, *[FadeOut(m) for m in others(self, head, k.ax)])
        ax = axes([-0.6, 8.2, 1], [-0.6, 6.3, 1], 7.4, 4.3, axis_config={"include_ticks": False})
        ax.shift(np.array([0, -0.75, 0]) - ax.get_center())
        nx, ny = axis_names(ax)
        self.cue(0.60, 1.80, ReplacementTransform(k.ax, ax))
        self.cue(1.80, 2.30, FadeIn(nx, ny))
        P = ax.c2p

        # ---- Single-valued, multivalued ----
        C = VGroup(*[ParametricFunction(lambda t, i=i: P(*piece_at(i, t)), t_range=[0, 1, 0.01],
                                        color=OBJ1, stroke_width=W_CURVE) for i in range(3)])

        def rising(x):
            return 0.7 + 0.25 * (x - 0.6) + 0.07 * (x - 0.6) ** 2

        single = ax.plot(rising, x_range=[0.6, 7.1, 0.02], color=OBJ1, stroke_width=W_CURVE)
        xv = 3.3
        vert = guide(P(xv, 0), P(xv, 5.9), BUILD)
        once = point(P(xv, rising(xv)), BUILD)
        # 1067.04 "You see, this comes up with our whole idea of why ... single-valued functions"
        self.cue(5.80, 7.80, Create(single))
        # 1079.94 "always stick to single-valued functions"
        self.cue(18.60, 20.00, Create(vert), FadeIn(once, scale=2))
        self.cue(21.60, 22.10, FadeOut(vert, once))
        # 1083.60 "do away with multivalued functions?"
        self.cue(22.30, 22.70, FadeOut(single))
        self.until(22.70)
        for c in C:
            self.play(Create(c), run_time=0.45, rate_func=linear)
        vert = guide(P(xv, 0), P(xv, 5.9), BUILD)
        hits = VGroup(*[point(P(*piece_at(i, t_at(i, xv))), BUILD) for i in range(3)])
        self.cue(24.10, 25.40, Create(vert), LaggedStart(*[FadeIn(h, scale=2) for h in hits], lag_ratio=0.5))
        self.cue(26.60, 27.10, FadeOut(vert, hits))
        # 1088.94 "always break down a multivalued function into a union of single-valued functions."
        say = Tex("Multivalued function", " $=$ ", "union of ", "single-valued functions", font_size=F_MAIN)
        say.move_to(np.array([0, 2.4, 0]))
        self.cue(27.70, 32.40, Write(say, rate_func=linear))

        # ---- The curve C, cut at its vertical tangents ----
        # 1095.28 "the curve c here as being y equals f of x"
        name = formula("C", r"\colon", "y=f(x)", color=OBJ1).next_to(P(7.1, 5.3), RIGHT, buff=0.3)
        self.cue(34.40, 37.20, Write(name))
        # 1098.36 "which plots like this"
        runner = point(P(*piece_at(0, 0)), BUILD)

        def along(d, s):
            i = min(int(3 * s), 2)
            d.move_to(P(*piece_at(i, 3 * s - i)))

        self.play(FadeIn(runner), run_time=0.2)
        self.play(UpdateFromAlphaFunc(runner, along), run_time=2.7, rate_func=linear)
        self.play(FadeOut(runner), run_time=0.3)
        # 1102.06 "the points at which I have vertical tangents"
        cuts = [P(6.1, 2.2), P(0.9, 3.8)]
        dots = VGroup(*[point(p, BUILD) for p in cuts])
        tans = VGroup(*[guide(p + DOWN * 0.45, p + UP * 0.45, BUILD) for p in cuts])
        self.cue(41.00, 42.90, *[FadeIn(d, scale=2) for d in dots], *[Create(t) for t in tans])
        # 1105.10 "and break the curve up at those particular points."
        gap = 0.3
        self.cue(44.00, 44.40, FadeOut(tans, dots))
        self.cue(44.40, 45.90, C[0].animate.shift(DOWN * gap), C[2].animate.shift(UP * gap))
        # 1109.56 "c1, c2, and c3."
        l1 = formula("C_1", color=OBJ1).move_to(P(6.75, 1.3))
        l2 = formula("C_2", color=OBJ1).move_to(P(4.6, 3.55))
        l3 = formula("C_3", color=OBJ1).move_to(P(*piece_at(2, t_at(2, 3.6))) + UP * (gap + 0.42))
        self.cue(48.20, 50.40, LaggedStart(Write(l1), Write(l2), Write(l3), lag_ratio=0.7))
        # 1111.84 "Notice that c is the union of c1, c2, and c3"
        union = formula("C", "=", "C_1", r"\cup", "C_2", r"\cup", "C_3").move_to(np.array([5.3, -0.4, 0]))
        for i in (0, 2, 4, 6):
            union[i].set_color(OBJ1)
        self.cue(50.80, 55.10, Write(union))
        # 1117.76 "each of the curves, c1, c2, and c3"
        self.cue(56.00, 59.00, LaggedStart(*[Indicate(m, color=BUILD, scale_factor=1.25) for m in (l1, l2, l3)],
                                           lag_ratio=0.6))

        def runs(i, dy, back, seconds):
            """Un point parcourt le morceau i de gauche a droite."""
            d = point(ORIGIN, BUILD).set_opacity(0)

            def step(m, s):
                m.move_to(P(*piece_at(i, 1 - s if back else s)) + UP * dy)
                m.set_opacity(np.interp(s, (0, 0.08, 0.92, 1), (0, 1, 1, 0)))

            return UpdateFromAlphaFunc(d, step, run_time=seconds, rate_func=linear)

        # 1120.48 "are either always rising"
        self.until(59.20)
        self.play(runs(0, -gap, False, 2.0), runs(2, gap, False, 2.0))
        # 1122.68 "or always falling."
        self.until(61.30)
        self.play(runs(1, 0, True, 2.0))

        self.head = head
        self.keep = SimpleNamespace(ax=ax, nx=nx, ny=ny)
        self.until(DURATION)
