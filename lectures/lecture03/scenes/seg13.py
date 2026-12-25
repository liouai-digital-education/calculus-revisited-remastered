"""
Lecture 3, sequence 13 - A function that doubles back as a union of one-to-one functions; sin^-1(1/2).
Board 3 (left, bottom): curve from about (0.2, 1.0), maximum (2.4, 4.1), minimum (4.4, 1.7), maximum (7.5, 4.9),
then a steep fall through the x-axis; [dark] dots at the three horizontal tangents; horizontal line at level p,
verticals down to x1, x2, x3 from the first three intersections; below: sin^-1 1/2 = ?
Source: work/audio.mp3, [1125.04 s, 1236.56 s], target duration 111.52 s.
Times below are local: t_local = t_abs - 1125.04 (faster-whisper word timestamps, work/timestamps.json).

local  | abs     | spoken cue                                                  | visual action
  0.10 | 1125.14 | "In a similar way"                                          | the pieces leave, the axes stay
  3.00 | 1128.04 | "when we have a function which doubles back"                | Create the curve
 18.70 | 1143.74 | "if a function is multivalued, the inverse function"        | Write the implication
 28.00 | 1153.04 | "you interchange the domain and the range ... flips over"   | the graph flips over, x and y exchanged
 33.40 | 1158.44 | "all I want you to see here is that what?"                  | the graph flips back
 40.10 | 1165.14 | "the points at which horizontal tangents occur"             | three points, dashed tangents
 43.10 | 1168.14 | "break down the curve like this"                            | the four pieces come apart
 49.40 | 1174.44 | "the curve down into a union of one-to-one functions"       | Write the sentence
 54.00 | 1179.04 | "The hardship being, of course"                             | the pieces join again
 56.60 | 1181.64 | "start with a point like this"                              | p on the y-axis
 59.60 | 1184.64 | "rather difficult, unless you invent some scheme"           | horizontal line at level p
 62.50 | 1187.54 | "to know which of the points here"                          | the intersections, then x1, x2, x3, x4
 67.50 | 1192.54 | "In terms of our previous experience"                       | everything leaves
 70.50 | 1195.54 | "I am thinking of the angle whose sine is one-half"         | Write sin^-1 1/2 = ?
 74.70 | 1199.74 | "There are, you see, infinitely many"                       | sine curve, level 1/2, the angles
 84.40 | 1209.44 | "and the angle is between minus 90 degrees and plus 90"     | -90 and 90 degrees, the piece in between
 88.50 | 1213.54 | "then the only possible answer"                             | the other angles fade
 91.90 | 1216.94 | "angle must be 30 degrees"                                  | ? -> 30 degrees
 94.70 | 1219.74 | "when you have a function which is not"                     | all the angles again; Write the implication
111.52 | 1236.56 | (start of segment 14)                                       | end

Slips handled: "a function which is not single-valued" (1161 s and 1221 s) means not one-to-one, and the text
says so; "infinitely many functions whose sine is 1/2" (1200 s) means angles, and angles are shown.
Off-board (to report): the two implications and the "union" sentence (spoken), the flipped graph, the separation
of the pieces, the label x4 (the board leaves the fourth intersection unnamed), the whole graph of the sine with
its angles in degrees, -90, 90 and 30 degrees (spoken).
"""

import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "assets"))
from manim import *
from charte import *

T0 = 1125.04       # absolute start of the sequence in audio.mp3
DURATION = 111.52  # 1236.56 - 1125.04

# Board curve: knots (x, y, slope); horizontal tangents at the three inner knots
KNOTS = [(0.2, 1.0, 2.8), (2.4, 4.1, 0), (4.4, 1.7, 0), (7.5, 4.9, 0), (10.5, -0.9, -5.2)]
LEVEL = 3.1


def board(x):
    """Courbe du tableau (cubiques de Hermite entre les noeuds)."""
    i = next((j for j in range(3) if x <= KNOTS[j + 1][0]), 3)
    (x0, y0, m0), (x1, y1, m1) = KNOTS[i], KNOTS[i + 1]
    h = x1 - x0
    t = (x - x0) / h
    return ((2 * t ** 3 - 3 * t ** 2 + 1) * y0 + (t ** 3 - 2 * t ** 2 + t) * h * m0
            + (3 * t ** 2 - 2 * t ** 3) * y1 + (t ** 3 - t ** 2) * h * m1)


def x_at(i, y):
    """Abscisse du point de hauteur y sur le morceau i (dichotomie)."""
    lo, hi = KNOTS[i][0], KNOTS[i + 1][0]
    up = board(hi) > board(lo)
    for _ in range(50):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if (board(mid) < y) == up else (lo, mid)
    return lo


class Lecture03Seg13(Scene):
    def until(self, t):
        """Attend jusqu'au temps local t (s), cale sur la table des reperes."""
        dt = t - self.renderer.time
        if dt > 1 / 60:
            self.wait(dt)

    def cue(self, start, end, *anims):
        self.until(start)
        self.play(*anims, run_time=end - start)

    def construct(self):
        # ---- Final state of seg12 ----
        prev = final_state(__file__, 12)
        self.add(*prev.mobjects)
        head, k = prev.head, prev.keep
        self.cue(0.10, 0.60, *[FadeOut(m) for m in others(self, head, k.ax)])
        ax = axes([-0.6, 11.6, 1], [-1.3, 5.9, 1], 8.4, 4.6, axis_config={"include_ticks": False})
        ax.shift(np.array([0, -0.6, 0]) - ax.get_center())
        nx, ny = axis_names(ax)
        self.cue(0.60, 1.80, ReplacementTransform(k.ax, ax))
        self.cue(1.80, 2.30, FadeIn(nx, ny))
        P = ax.c2p

        def sentence(*parts):
            return Tex(*parts, font_size=F_MAIN).move_to(np.array([0, 2.45, 0]))

        # ---- A curve that doubles back ----
        # 1128.04 "when we have a function which doubles back"
        C = VGroup(*[ax.plot(board, x_range=[KNOTS[i][0], KNOTS[i + 1][0], 0.02], color=OBJ1,
                             stroke_width=W_CURVE) for i in range(4)])
        self.until(3.00)
        for c in C:
            self.play(Create(c), run_time=0.75, rate_func=linear)
        # 1143.74 "if a function is multivalued, the inverse function cannot be one-to-one."
        imp = sentence("Multivalued function", r" $\Rightarrow$ ", "inverse not one-to-one")
        self.cue(18.70, 25.60, Write(imp, rate_func=linear))

        # 1153.96 "interchange the domain and the range, you see sort of the curve flips over"
        G = VGroup(ax, C)
        G0 = G.copy()
        c0 = ax.get_center()
        turned = 0.54 * np.array([[0, 1, 0], [1, 0, 0], [0, 0, 0]])

        def fold(s):
            m = (1 - s) * np.diag([1.0, 1.0, 0.0]) + s * turned
            for a, b in zip(G.get_family(), G0.get_family()):
                if len(b.points):
                    a.points = c0 + (b.points - c0) @ m.T
            return m

        def at(p, m, d):
            return c0 + m @ (p - c0) + d

        nx2 = formula("x", color=MUTED, size=F_LABEL).move_to(at(ax.x_axis.get_end(), turned, UP * 0.25))
        ny2 = formula("y", color=MUTED, size=F_LABEL).move_to(at(ax.y_axis.get_end(), turned, RIGHT * 0.25))
        self.cue(28.00, 28.40, FadeOut(nx, ny))
        self.cue(28.40, 30.60, UpdateFromAlphaFunc(G, lambda _, s: fold(s)))
        self.cue(30.60, 31.00, FadeIn(nx2, ny2))
        # 1158.54 "all I want you to see here is that what?"
        self.cue(33.40, 33.80, FadeOut(nx2, ny2, imp))
        self.cue(33.80, 35.30, UpdateFromAlphaFunc(G, lambda _, s: fold(1 - s)))
        self.cue(35.30, 35.70, FadeIn(nx, ny))

        # ---- Cut at the horizontal tangents ----
        # 1164.96 "the points at which horizontal tangents occur"
        tops = [P(x, y) for x, y, _ in KNOTS[1:4]]
        dots = VGroup(*[point(p, BUILD) for p in tops])
        tans = VGroup(*[guide(p + LEFT * 0.5, p + RIGHT * 0.5, BUILD) for p in tops])
        self.cue(39.80, 42.30, LaggedStart(*[AnimationGroup(FadeIn(d, scale=2), Create(t))
                                             for d, t in zip(dots, tans)], lag_ratio=0.5))
        # 1168.14 "break down the curve like this"
        self.cue(42.90, 43.30, FadeOut(dots, tans))
        shifts = [0, 0.15, 0.3, 0.45]
        self.cue(43.30, 45.00, *[c.animate.shift(RIGHT * d) for c, d in zip(C, shifts)])
        # 1173.4 "we can break the curve down into a union of one-to-one functions."
        uni = sentence("Function not one-to-one", " $=$ ", "union of ", "one-to-one functions")
        self.cue(48.60, 53.20, Write(uni, rate_func=linear))
        # 1178.80 "The hardship being, of course"
        self.cue(54.00, 55.20, FadeOut(uni), *[c.animate.shift(LEFT * d) for c, d in zip(C, shifts)])

        # ---- Which point? ----
        # 1181.96 "start with a point like this"
        pt = point(P(0, LEVEL), BUILD)
        lp = formula("p", color=BUILD).move_to(P(0, LEVEL) + LEFT * 0.32)
        self.cue(56.60, 57.60, FadeIn(pt, scale=2), FadeIn(lp))
        # 1184.6 "rather difficult, unless you invent some scheme"
        xs = [x_at(i, LEVEL) for i in range(4)]
        line = Line(P(0, LEVEL), P(10.9, LEVEL), color=BUILD, stroke_width=W_BUILD)
        self.cue(59.40, 61.20, Create(line, rate_func=linear))
        # 1187.68 "which of the points here you want to single out."
        hits = VGroup(*[point(P(x, LEVEL), BUILD) for x in xs])
        drops = VGroup(*[guide(P(x, LEVEL), P(x, 0), BUILD) for x in xs])
        names = VGroup(*[formula(f"x_{i + 1}").move_to(P(x, 0) + DOWN * 0.3) for i, x in enumerate(xs)])
        self.cue(62.50, 66.30, LaggedStart(*[Succession(FadeIn(h, scale=2, run_time=0.5), Create(g, run_time=0.6),
                                                        FadeIn(n, run_time=0.4))
                                             for h, g, n in zip(hits, drops, names)], lag_ratio=0.5))

        # ---- The angle whose sine is 1/2 ----
        # 1191.98 "In terms of our previous experience"
        self.cue(67.60, 68.20, *[FadeOut(m) for m in others(self, head)])
        # 1195.54 "I am thinking of the angle whose sine is one-half."
        ask = formula(r"\sin^{-1}", r"\tfrac{1}{2}", r"=\ ", "?", size=F_MAIN).move_to(np.array([0, 2.45, 0]))
        sx = axes([-420, 460, 90], [-1.5, 1.6, 1], 11.6, 3.9, axis_config={"include_ticks": False})
        sx.shift(np.array([0, -0.55, 0]) - sx.get_center())
        S = sx.c2p
        self.cue(70.20, 72.00, Write(ask))

        def sine(a, b, color=OBJ1):
            return sx.plot(lambda x: np.sin(x * DEGREES), x_range=[a, b, 2], color=color, stroke_width=W_CURVE)

        wave = sine(-410, 440)
        ln = formula(r"y=\sin x", color=OBJ1).move_to(S(245, 1.05))
        snx, sny = axis_names(sx)
        self.cue(72.20, 73.20, FadeIn(sx, snx, sny))
        self.cue(73.20, 75.00, Create(wave, rate_func=linear), FadeIn(ln))
        # 1199.74 "There are, you see, infinitely many [angles] whose sine is equal to one-half."
        level = Line(S(-410, 0.5), S(440, 0.5), color=BUILD, stroke_width=W_BUILD)
        half = formula(r"\tfrac{1}{2}", color=BUILD).move_to(S(0, 0.5) + LEFT * 0.25 + UP * 0.38)
        self.cue(75.10, 76.10, Create(level, rate_func=linear), FadeIn(half))

        def angle(d):
            return VGroup(point(S(d, 0.5), BUILD), guide(S(d, 0.5), S(d, 0), BUILD),
                          formula(rf"{d}^\circ", size=F_LABEL).move_to(S(d, 0) + DOWN * 0.27))

        A = {d: angle(d) for d in (30, 150, 390, -210, -330)}
        self.cue(76.10, 79.40, LaggedStart(*[FadeIn(a) for a in A.values()], lag_ratio=0.5))
        # 1209.4 "and the angle is between minus 90 degrees and plus 90 degrees"
        bounds = [VGroup(guide(S(d, 0), S(d, s), INK),
                         formula(rf"{d}^\circ", size=F_LABEL).move_to(S(d, 0) + DOWN * 0.27 * s))
                  for d, s in ((-90, -1), (90, 1))]
        piece = sine(-90, 90, BUILD)
        self.cue(85.60, 86.70, FadeIn(bounds[0]))
        self.cue(86.90, 88.10, FadeIn(bounds[1]), Create(piece))
        # 1213.5 "then the only possible answer is the angle must be 30 degrees."
        rest = VGroup(*[A[d] for d in (150, 390, -210, -330)])
        self.cue(88.50, 89.50, FadeOut(rest), wave.animate.set_stroke(opacity=0.35))
        ans = formula(r"\sin^{-1}", r"\tfrac{1}{2}", r"=\ ", r"30^\circ", size=F_MAIN).move_to(ask)
        self.cue(91.60, 92.80, *[ReplacementTransform(ask[i], ans[i]) for i in range(3)], FadeOut(ask[3]),
                 FadeIn(ans[3]), Indicate(A[30][2], color=BUILD, scale_factor=1.3))
        # 1219.02 "when you have a function which is not [one-to-one], the inverse will be a multi-valued function."
        self.cue(94.00, 94.80, FadeOut(ans, piece, *bounds), FadeIn(rest), wave.animate.set_stroke(opacity=1))
        last = sentence("Function not one-to-one", r" $\Rightarrow$ ", "multivalued inverse")
        self.cue(95.00, 99.80, Write(last, rate_func=linear))

        self.head = head
        self.keep = SimpleNamespace()
        self.until(DURATION)
