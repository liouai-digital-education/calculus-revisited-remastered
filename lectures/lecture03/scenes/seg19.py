"""
Lecture 3, sequence 19 - (x1, y1) and (y1, x1) are mirror images in the line y = x.
Board 5 (left, bottom): Q(x1, y1), P(y1, x1), segments OP, OQ, PQ [dark], equal-length ticks, equal angles, the
bisector from O with its right-angle mark, prolonged and labelled y=x. Board 5 (middle): y=2x-7, y=(x+7)/2 and
y=x [dark] on the same axes.
Source: work/audio.mp3, [1882.36 s, 1975.18 s], target duration 92.82 s.
Times below are local: t_local = t_abs - 1882.36 (faster-whisper word timestamps, work/timestamps.json).

local  | abs     | spoken cue                                                  | visual action
  0.10 | 1882.46 | "Now, what is the relationship"                             | the previous graph leaves, new axes
  2.60 | 1884.96 | "the point x1 comma y1"                                     | the point (x1, y1)
  4.90 | 1887.26 | "and the point y1 comma x1"                                 | the point (y1, x1)
  7.60 | 1889.96 | "If we draw this little diagram"                            | the sides of the two triangles
 10.60 | 1892.96 | "a couple of congruent triangles"                           | the two triangles are filled
 13.60 | 1895.96 | "This length equals this length"                            | ticks on OQ, then on OP
 15.80 | 1898.16 | "This angle equals this angle"                              | arcs at O
 21.00 | 1903.36 | "this makes triangle O, P, Q, isosceles"                    | PQ, letters O, P, Q, triangle filled
 25.50 | 1907.86 | "I draw the angle bisector of angle O"                      | bisector, two equal half-angles
 33.10 | 1915.46 | "perpendicular bisector of the base"                        | right angle, equal halves of PQ
 41.90 | 1924.26 | "this angle equal to this angle"                            | the two angles between the axes and the bisector
 44.90 | 1927.26 | "a 45 degree angle"                                         | 45 degrees
 47.90 | 1930.26 | "the line that I've drawn is indeed y equals x"             | the bisector prolonged, y = x
 52.20 | 1934.56 | "P and Q are symmetrically located"                         | Q folds over the line onto P
 58.40 | 1940.78 | "going back to our original problem"                        | axes with C1 and C2
 66.30 | 1948.66 | "they are mirror images of one another"                     | C1 folds over y = x onto C2; Write the result
 75.80 | 1958.16 | "how are the curves y equal 2x minus 7"                     | the two lines
 85.50 | 1967.86 | "mirror images of one another"                              | the first line folds over y = x onto the second
 92.82 | 1975.18 | (start of segment 20)                                       | end

Same unit on both axes in the three drawings: Q = (7.5, 3.7), P = (3.7, 7.5), so OP = OQ, the bisector meets PQ
at its midpoint (5.6, 5.6) at a right angle, and lies on y = x. The folds are true reflections in y = x.
Off-board (to report): "45 degrees" (spoken, not written), the ticks on the two halves of PQ, the filled triangles,
the folds, C1 and C2 drawn as in sequence 18 with the line y = x, the sentence "C1 and C2 are mirror images..." (spoken).
"""

import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "assets"))
from manim import *
from charte import *

T0 = 1882.36       # absolute start of the sequence in audio.mp3
DURATION = 92.82   # 1975.18 - 1882.36

X1, Y1 = 7.5, 3.7


def f(x):
    return x ** 2 / 12


def fold_over(source, o, end_color):
    """Copie de source repliee autour de la droite y = x passant par o (unites egales)."""
    start_color = source.get_color()

    def update(m, s):
        c = np.cos(s * PI)
        # projection sur la droite + c * composante perpendiculaire
        mat = 0.5 * np.array([[1 + c, 1 - c, 0], [1 - c, 1 + c, 0], [0, 0, 0]])
        m.points = o + (source.points - o) @ mat.T
        m.set_color(interpolate_color(start_color, ManimColor(end_color), s))

    copy = source.copy()
    return copy, UpdateFromAlphaFunc(copy, update)


class Lecture03Seg19(Scene):
    def until(self, t):
        """Attend jusqu'au temps local t (s), cale sur la table des reperes."""
        dt = t - self.renderer.time
        if dt > 1 / 60:
            self.wait(dt)

    def cue(self, start, end, *anims):
        self.until(start)
        self.play(*anims, run_time=end - start)

    def construct(self):
        # ---- Final state of seg18 ----
        prev = final_state(__file__, 18)
        self.add(*prev.mobjects)
        head = prev.head
        self.cue(0.10, 0.60, *[FadeOut(m) for m in others(self, head)])

        # ---- The points Q(x1, y1) and P(y1, x1) ----
        U = 0.44
        ax = axes([-1.2, 9.6, 1], [-1.2, 9.6, 1], 10.8 * U, 10.8 * U, axis_config={"include_ticks": False})
        ax.shift(np.array([-1.9, -1.95, 0]) - ax.c2p(0, 0))
        c = ax.c2p
        O, Q, P = c(0, 0), c(X1, Y1), c(Y1, X1)
        names = VGroup(*axis_names(ax))
        self.cue(0.70, 1.90, Create(ax), FadeIn(names))
        dq, dp = point(Q, BUILD), point(P, BUILD)
        nq = formula("Q", "(x_1,y_1)", size=F_LABEL).next_to(Q, RIGHT, buff=0.2)
        np_ = formula("P", "(y_1,x_1)", size=F_LABEL).next_to(P, UP, buff=0.18)
        # 1884.96 "the point x1 comma y1 and the point y1 comma x1?"
        self.cue(2.60, 3.90, FadeIn(dq, scale=2), FadeIn(nq[1]))
        self.cue(4.90, 6.20, FadeIn(dp, scale=2), FadeIn(np_[1]))

        # ---- Two congruent triangles ----
        # 1889.96 "If we draw this little diagram"
        A, B = c(X1, 0), c(0, X1)
        oq, op = [Line(O, z, color=INK, stroke_width=3) for z in (Q, P)]
        sq, sp = [Line(a, b, color=MUTED, stroke_width=W_BUILD) for a, b in ((A, Q), (B, P))]
        self.cue(7.60, 9.00, Create(sq), Create(sp))
        self.cue(9.00, 10.40, Create(oq), Create(op))
        # 1892.96 "we have a couple of congruent triangles here."
        tq = Polygon(O, A, Q, stroke_width=0, fill_color=OBJ1, fill_opacity=0.25)
        tp = Polygon(O, B, P, stroke_width=0, fill_color=OBJ2, fill_opacity=0.25)
        self.cue(10.60, 12.60, LaggedStart(FadeIn(tq), FadeIn(tp), lag_ratio=0.5))

        def tick(a, b, n=1):
            """n petits traits perpendiculaires au milieu de [a, b]."""
            d = (b - a) / np.linalg.norm(b - a)
            perp = np.array([-d[1], d[0], 0])
            mid = (a + b) / 2
            return VGroup(*[Line(mid + d * e - perp * 0.11, mid + d * e + perp * 0.11, color=BUILD, stroke_width=3)
                            for e in (np.arange(n) - (n - 1) / 2) * 0.09])

        def arc(r, a, b, color=BUILD, w=3):
            return Arc(radius=r, start_angle=a, angle=b - a, arc_center=O, color=color, stroke_width=w)

        # 1895.96 "This length equals this length."
        kq, kp = tick(O, Q), tick(O, P)
        self.cue(13.60, 14.30, Create(kq))
        self.cue(14.60, 15.30, Create(kp))
        # 1898.16 "This angle equals this angle."
        t = np.arctan2(Y1, X1)
        aq, ap = arc(0.62, 0, t), arc(0.62, PI / 2, PI / 2 - t)
        self.cue(15.80, 16.80, Create(aq))
        self.cue(17.20, 18.20, Create(ap))

        # ---- Triangle OPQ is isosceles ----
        # 1903.36 "this makes triangle O, P, Q, isosceles."
        pq = Line(P, Q, color=INK, stroke_width=3)
        no = formula("O", size=F_LABEL).move_to(O + np.array([0.24, -0.24, 0]))
        tri = Polygon(O, P, Q, stroke_width=0, fill_color=BUILD, fill_opacity=0.2)
        self.cue(20.50, 21.50, FadeOut(tq, tp), Create(pq))
        self.cue(21.50, 22.10, FadeIn(no))
        self.cue(22.20, 22.70, FadeIn(np_[0]))
        self.cue(22.80, 23.30, FadeIn(nq[0]))
        self.cue(23.40, 24.60, FadeIn(tri))
        # 1907.86 "I draw the angle bisector of angle O."
        M = (P + Q) / 2
        bis = Line(O, M, color=INK, stroke_width=3)
        self.cue(25.70, 27.70, Create(bis))
        h1, h2 = arc(0.95, t, PI / 4), arc(0.95, PI / 2 - t, PI / 4)
        self.cue(27.80, 29.00, Create(h1), Create(h2))
        # 1915.46 "is the perpendicular bisector of the base"
        e1, e2 = (O - M) / np.linalg.norm(O - M) * 0.2, (P - M) / np.linalg.norm(P - M) * 0.2
        right = VMobject(color=BUILD, stroke_width=3).set_points_as_corners([M + e1, M + e1 + e2, M + e2])
        kb = VGroup(tick(P, M, 2), tick(M, Q, 2))
        self.cue(33.10, 34.30, Create(right))
        self.cue(34.40, 35.80, Create(kb))
        self.cue(39.00, 40.80, Indicate(right, color=BUILD, scale_factor=1.5), Indicate(kb, color=BUILD, scale_factor=1.1))
        # 1924.26 "that makes this angle equal to this angle"
        b1, b2 = arc(1.3, 0, PI / 4), arc(1.3, PI / 2, PI / 4)
        self.cue(42.20, 43.10, Create(b1))
        self.cue(43.40, 44.30, Create(b2))
        # 1927.26 "that makes this a 45 degree angle."
        deg = formula(r"45^\circ", color=BUILD, size=F_LABEL).move_to(O + 1.75 * np.array([np.cos(0.21), np.sin(0.21), 0]))
        self.cue(44.80, 46.00, FadeIn(deg), FadeOut(aq, ap, h1, h2, b2, kq, kp))
        # 1930.26 "the line that I've drawn is indeed y equals x."
        diag = Line(c(-1, -1), c(8.7, 8.7), color=INK, stroke_width=3)
        nd = formula("y=x", size=F_BODY).next_to(c(8.7, 8.7), RIGHT, buff=0.2)
        self.cue(48.20, 49.60, Create(diag))
        self.cue(49.60, 50.80, Write(nd))
        # 1934.56 "P and Q are symmetrically located with respect to the line y equals x."
        self.remove(bis)
        self.cue(51.40, 52.10, FadeOut(tri, oq, op, sq, sp, b1, deg))
        ghost = dq.copy()
        self.cue(52.40, 55.20, UpdateFromAlphaFunc(ghost, lambda m, s: m.move_to(M + np.cos(s * PI) * (Q - M))))
        self.remove(ghost)
        self.cue(56.20, 57.80, Indicate(diag, color=BUILD, scale_factor=1), Indicate(nd, color=BUILD, scale_factor=1.15))

        # ---- C1 and C2 ----
        # 1940.78 "going back to our original problem here, the curves c1 and c2"
        self.cue(58.60, 59.20, *[FadeOut(m) for m in others(self, head)])
        V = 0.4
        ax = axes([-0.6, 10.2, 1], [-0.6, 10.2, 1], 10.8 * V, 10.8 * V, axis_config={"include_ticks": False})
        ax.shift(np.array([-2.3, -2.45, 0]) - ax.c2p(0, 0))
        c1 = ax.plot(f, x_range=[0, 9, 0.02], color=OBJ1, stroke_width=W_CURVE)
        c2 = ParametricFunction(lambda s: ax.c2p(f(s), s), t_range=[0, 9, 0.02], color=OBJ2, stroke_width=W_CURVE)
        n1 = formula("C_1", r"\colon", "y=f(x)", color=OBJ1).next_to(ax.c2p(9, f(9)), RIGHT, buff=0.3)
        n2 = formula("C_2", r"\colon", "y=f^{-1}(x)", color=OBJ2).next_to(ax.c2p(f(9), 9), UP, buff=0.2).shift(LEFT * 0.35)
        dg = Line(ax.c2p(0, 0), ax.c2p(8.4, 8.4), color=INK, stroke_width=3)
        ng = formula("y=x").next_to(ax.c2p(8.4, 8.4), RIGHT, buff=0.2)
        self.cue(59.40, 60.60, Create(ax), FadeIn(*axis_names(ax)))
        self.cue(61.80, 63.20, Create(c1), FadeIn(n1))
        self.cue(63.40, 64.80, Create(c2), FadeIn(n2))
        self.cue(65.00, 66.20, Create(dg), FadeIn(ng))
        # 1948.66 "they are mirror images of one another with respect to the line y equals x."
        copy, fold = fold_over(c1, ax.c2p(0, 0), OBJ2)
        res = Tex("$C_1$", " and ", "$C_2$", " are mirror images with respect to the line ", "$y=x$", font_size=F_BODY)
        res[0].set_color(OBJ1)
        res[2].set_color(OBJ2)
        res.move_to(np.array([0, 2.55, 0]))
        self.cue(66.40, 69.40, fold)
        self.remove(copy)
        self.cue(69.50, 72.40, Write(res))
        self.cue(72.80, 73.80, Create(boxed(res)))

        # ---- The two lines ----
        # 1958.16 "going back to the problem of how are the curves y equal 2x minus 7"
        self.cue(75.90, 76.40, *[FadeOut(m) for m in others(self, head)])
        W = 0.29
        bx = axes([-8.2, 9, 1], [-7.8, 9, 1], 17.2 * W, 16.8 * W, axis_config={"include_ticks": False})
        bx.shift(np.array([-0.3, -0.62, 0]) - bx.c2p(0, 0))
        l1 = Line(bx.c2p(-0.2, -7.4), bx.c2p(7.75, 8.5), color=OBJ1, stroke_width=W_CURVE)
        l2 = Line(bx.c2p(-7.4, -0.2), bx.c2p(8.5, 7.75), color=OBJ2, stroke_width=W_CURVE)
        m1 = formula("y=2x-7", color=OBJ1).next_to(bx.c2p(7.6, 8.5), LEFT, buff=0.25)
        m2 = formula(r"y=\frac{x+7}{2}", color=OBJ2).next_to(bx.c2p(8.6, 7.8), RIGHT, buff=0.25)
        self.cue(76.60, 77.80, Create(bx), FadeIn(*axis_names(bx)))
        self.cue(78.40, 80.40, Create(l1), Write(m1))
        self.cue(80.60, 82.80, Create(l2), Write(m2))
        # 1966.76 "the answer is they are mirror images of one another with respect to the line y equals x."
        lx = Line(bx.c2p(-6.8, -6.8), bx.c2p(8.6, 8.6), color=INK, stroke_width=3)
        mx = formula("y=x").next_to(bx.c2p(-6.5, -6.5), RIGHT, buff=0.3)
        self.cue(83.60, 85.20, Create(lx), FadeIn(mx))
        copy, fold = fold_over(l1, bx.c2p(0, 0), OBJ2)
        self.cue(85.50, 88.00, fold)
        self.remove(copy)
        # 1973.56 "with respect to that line."
        self.cue(90.40, 92.00, Indicate(lx, color=BUILD, scale_factor=1), Indicate(mx, color=BUILD, scale_factor=1.15))

        self.head = head
        self.keep = SimpleNamespace(l1=l1, m1=m1, l2=l2, m2=m2)
        self.until(DURATION)
