"""
Lecture 3, sequence 22 - Matching the pieces: K1 with K1^-1, K2 with K2^-1.
Board 6 (right): K1: y=x^2, x>=0; four half-parabolas from O: K1 (quadrant I), K1^-1: y=+sqrt(x) (quadrant I),
K2 [dark] (quadrant II), K2^-1 [dark] (quadrant IV); y=x [dark], solid in quadrant I, dashed in quadrant III; hatch
marks on K2 and K1^-1 (the wrong pair); arrow from the x-axis up to K1^-1.
Source: work/audio.mp3, [2257.68 s, 2384.54 s], target duration 126.86 s.
Times below are local: t_local = t_abs - 2257.68 (faster-whisper word timestamps, work/timestamps.json).

local  | abs     | spoken cue                                                  | visual action
  0.10 | 2257.78 | "We can conclude our example"                               | the sine leaves, new axes
  4.40 | 2262.08 | "y equals x squared"                                        | curve y = x^2
 12.40 | 2270.08 | "our pieces k2 and k1"                                      | the halves take their colours
 16.00 | 2273.68 | "piece being k2, ... piece being k1"                        | names K2, K1
 22.30 | 2279.98 | "the inverse of k1 is this curve here"                      | curve K1^-1, then its name
 28.80 | 2286.48 | "The inverse of k2 is this curve here"                      | curve K2^-1, then its name
 38.20 | 2295.88 | "the inverse of either this curve or this curve"            | Indicate K1, then K2
 46.00 | 2303.68 | "the 45 degree line, the line y equals x"                   | line y = x
 49.20 | 2306.88 | "k1 and k1 inverse are symmetric"                           | K1 folds over the line onto K1^-1
 57.70 | 2315.38 | "so are k2 and k2 inverse"                                  | K2 folds over the line onto K2^-1
 71.50 | 2329.18 | "k2 and k1 inverse"                                         | only these two stay bright
 79.30 | 2336.98 | "These two curves together are not symmetric"               | K2 folds over the line, away from K1^-1
 87.30 | 2344.98 | "for this particular curve, x and y are both positive"      | a point on K1^-1, x > 0, y > 0
 95.50 | 2353.18 | "that doesn't happen over here"                             | a point on K2, x < 0, y > 0
102.50 | 2360.18 | "take k1 and match that with k1 inverse"                    | this pair bright
105.00 | 2362.68 | "k2 and match that with k2 inverse"                         | that pair bright
117.70 | 2375.38 | "the curve itself is not one-to-one"                        | a horizontal line meets K2 and K1
123.40 | 2381.08 | "make sure that we match these things up properly"          | both folds together
126.86 | 2384.54 | (start of segment 23)                                       | end

Same unit on both axes; K1^-1 and K2^-1 are drawn from y = +sqrt(x) and y = -sqrt(x), and the folds are true
reflections in y = x. Blue: K1 and K1^-1; orange: K2 and K2^-1.
Slip handled: "for this particular curve, x and y are both positive": the curve is K1^-1, and "over here" is K2.
Off-board (to report): the formula y = -sqrt(x) beside K2^-1, x > 0, y > 0 and x < 0, y > 0 (spoken in part), the
folds, the horizontal line through K1 and K2.
"""

import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "assets"))
from manim import *
from charte import *

T0 = 2257.68       # absolute start of the sequence in audio.mp3
DURATION = 126.86  # 2384.54 - 2257.68

U = 0.64           # unite commune aux deux axes
R = 2.2
LOW = 0.2


def fold_over(source, o):
    """Copie de source repliee autour de la droite y = x passant par o (unites egales)."""
    def update(m, s):
        c = np.cos(s * PI)
        mat = 0.5 * np.array([[1 + c, 1 - c, 0], [1 - c, 1 + c, 0], [0, 0, 0]])
        m.points = o + (source.points - o) @ mat.T

    copy = source.copy()
    return copy, UpdateFromAlphaFunc(copy, update)


class Lecture03Seg22(Scene):
    def until(self, t):
        """Attend jusqu'au temps local t (s), cale sur la table des reperes."""
        dt = t - self.renderer.time
        if dt > 1 / 60:
            self.wait(dt)

    def cue(self, start, end, *anims):
        self.until(start)
        self.play(*anims, run_time=end - start)

    def construct(self):
        # ---- Final state of seg21 ----
        prev = final_state(__file__, 21)
        self.add(*prev.mobjects)
        head = prev.head
        self.cue(0.10, 0.60, *[FadeOut(m) for m in others(self, head)])

        # ---- y = x^2 and its two pieces ----
        ax = axes([-2.6, 5.8, 1], [-2.4, 5.2, 1], 8.4 * U, 7.6 * U, axis_config={"include_ticks": False})
        ax.shift(np.array([-1.0, -1.0, 0]) - ax.c2p(0, 0))
        c = ax.c2p
        O = c(0, 0)
        self.cue(0.80, 2.20, Create(ax), FadeIn(*axis_names(ax)))

        def curve(fx, fy, a, b, color):
            return ParametricFunction(lambda s: c(fx(s), fy(s)), t_range=[a, b, 0.01], color=color, stroke_width=W_CURVE)

        def one(s):
            return s

        def sqr(s):
            return s * s

        # 2261.28 "returning to our y equals x squared idea again."
        whole = curve(one, sqr, -R, R, INK)
        ny = formula("y=x^2").next_to(c(R, R * R), RIGHT, buff=0.3)
        self.cue(4.20, 6.20, Create(whole), FadeIn(ny))
        self.cue(8.60, 10.20, Indicate(ny, color=INK, scale_factor=1.15))
        # 2268.68 "we can think of it in terms of our pieces k2 and k1 as before"
        k1, k2 = curve(one, sqr, 0, R, OBJ1), curve(one, sqr, -R, 0, BUILD)
        self.cue(11.60, 13.60, Create(k2), Create(k1), FadeOut(ny))
        self.remove(whole)
        n1 = formula("K_1", r"\colon", r"\ y=x^2,", r"\ x\ge 0", color=OBJ1).next_to(c(R, R * R), RIGHT, buff=0.3)
        n2 = formula("K_2", r"\colon", r"\ y=x^2,", r"\ x<0", color=BUILD).next_to(c(-R, R * R), LEFT, buff=0.3)
        self.cue(15.80, 17.40, FadeIn(n2))
        self.cue(18.00, 19.60, FadeIn(n1))

        # ---- The two inverses ----
        # 2279.98 "the inverse of k1 is this curve here, which I'll call k1 inverse."
        i1, i2 = curve(sqr, one, 0, R, OBJ1), curve(sqr, lambda s: -s, 0, R, BUILD)
        j1 = formula("K_1^{-1}", r"\colon", r"\ y=+\sqrt{x}", color=OBJ1).next_to(c(R * R, R), RIGHT, buff=0.3)
        j2 = formula("K_2^{-1}", r"\colon", r"\ y=-\sqrt{x}", color=BUILD).next_to(c(R * R, -R), RIGHT, buff=0.3)
        self.cue(23.80, 25.80, Create(i1))
        self.cue(26.20, 28.20, Write(j1))
        # 2286.48 "The inverse of k2 is this curve here, which I'll call k2 inverse."
        self.cue(30.40, 32.60, Create(i2))
        self.cue(33.20, 35.20, Write(j2))
        # 2295.88 "I can find the inverse of either this curve or this curve."
        self.cue(39.20, 40.50, Indicate(k1, color=INK, scale_factor=1), Indicate(n1, color=OBJ1, scale_factor=1.08))
        self.cue(41.10, 42.50, Indicate(k2, color=INK, scale_factor=1), Indicate(n2, color=BUILD, scale_factor=1.08))

        # ---- Symmetry in y = x ----
        # 2303.68 "with respect to the 45 degree line, the line y equals x"
        D = 3.9
        dg = VGroup(DashedLine(c(-2.2, -2.2), O, color=INK, stroke_width=W_BUILD),
                    Line(O, c(D, D), color=INK, stroke_width=W_BUILD))
        nd = formula("y=x").next_to(c(D, D), RIGHT, buff=0.2)
        self.cue(45.80, 47.40, Create(dg, lag_ratio=0))
        self.cue(47.50, 48.60, FadeIn(nd))
        # 2306.88 "notice that k1 and k1 inverse are symmetric with respect to this 45 degree line."
        def fold(curve_, start, end):
            copy, anim = fold_over(curve_, O)
            self.cue(start, end, anim)
            self.remove(copy)

        fold(k1, 49.60, 53.00)
        # 2315.38 "so are k2 and k2 inverse."
        fold(k2, 57.60, 61.00)

        # ---- The wrong pair ----
        def bright(*keep):
            out = []
            for i, m in enumerate((k1, i1, k2, i2)):
                name = (n1, j1, n2, j2)[i]
                v = 1 if m in keep else LOW
                out += [m.animate.set_stroke(opacity=v), name.animate.set_opacity(v)]
            return out

        # 2326.18 "what I can't do is take, for example, k2 and k1 inverse."
        self.cue(69.80, 71.40, *bright(k2, i1))
        self.cue(71.70, 72.90, Indicate(n2, color=BUILD, scale_factor=1.08))
        self.cue(74.20, 75.60, Indicate(j1, color=OBJ1, scale_factor=1.08))
        # 2336.98 "These two curves together are not symmetric with respect to the 45 degree line."
        copy, anim = fold_over(k2, O)
        self.cue(79.30, 82.30, anim)
        self.cue(84.60, 85.20, FadeOut(copy))
        # 2344.58 "for this particular curve, x and y are both positive."
        a = 1.75
        pa = VGroup(guide(c(a * a, 0), c(a * a, a), INK), guide(c(0, a), c(a * a, a), INK), point(c(a * a, a), INK))
        ta = formula(r"x>0,\ y>0", size=F_LABEL).move_to(c(a * a, 0.75), aligned_edge=LEFT).shift(RIGHT * 0.2)
        self.cue(87.20, 88.60, FadeIn(pa))
        self.cue(88.80, 90.40, FadeIn(ta))
        # 2353.18 "and that doesn't happen over here."
        b = 1.75
        pb = VGroup(guide(c(-b, 0), c(-b, b * b), INK), guide(c(0, b * b), c(-b, b * b), INK), point(c(-b, b * b), INK))
        tb = formula(r"x<0,\ y>0", size=F_LABEL).move_to(c(-b, 1.5), aligned_edge=RIGHT).shift(LEFT * 0.25)
        self.cue(95.00, 96.00, FadeIn(pb))
        self.cue(96.00, 97.10, FadeIn(tb))
        # 2360.18 "either take k1 and match that with k1 inverse, k2 and match that with k2 inverse."
        self.cue(100.80, 101.50, FadeOut(pa, ta, pb, tb))
        self.cue(102.40, 104.00, *bright(k1, i1))
        self.cue(105.30, 106.90, *bright(k2, i2))
        self.cue(109.60, 110.80, *bright(k1, i1, k2, i2))
        # 2374.38 "once the curve itself is not one-to-one."
        q = 2.9
        lv = Line(c(-2.4, q), c(2.4, q), color=INK, stroke_width=W_BUILD)
        hits = VGroup(point(c(-np.sqrt(q), q), INK), point(c(np.sqrt(q), q), INK))
        self.cue(117.40, 118.60, Create(lv))
        self.cue(118.60, 119.40, FadeIn(hits, scale=1.5))
        self.cue(121.40, 122.00, FadeOut(lv, hits))
        # 2381.08 "we have to make sure that we match these things up properly."
        x1, f1 = fold_over(k1, O)
        x2, f2 = fold_over(k2, O)
        self.cue(123.20, 126.20, f1, f2)
        self.remove(x1, x2)

        self.head = head
        self.keep = SimpleNamespace()
        self.until(DURATION)
