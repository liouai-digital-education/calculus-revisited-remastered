"""
Lecture 2, sequence 19 - Deleted neighborhood, motivated by 0/0.
Board 4 = bottom-left photo of work/boards/board3-1.png, LEFT half, upper part: "Deleted Neighborhoods",
f(x) = (x^2-9)/(x-3), f(3) = 0/0, a number line ( 3 ) bracketing 3, and
f(x) = (x+3)(x-3)/(x-3) with the (x-3) factors struck through. (The stray "37" is ignored.)
Source: work/audio.mp3, [1487.06 s, 1575.28 s], target duration 88.22 s.
Times below are local: t_local = t_abs - 1487.06 (faster-whisper word timestamps, work/timestamps.json).

local  | abs      | spoken cue                                                   | visual action
  0.00 | 1487.06  | "The next important concept"                                 | FadeOut definition, key, graph, arrows, c+-h labels
  2.80 | 1489.86  | "connected with neighborhoods"                               | number line (neighborhood of c) moves to the right column
  5.26 | 1492.32  | "a deleted neighborhood"                                     | title -> "Deleted neighborhoods"
 10.02 | 1497.08  | "with 0 over 0"                                              | (hold)
 13.06 | 1500.12  | "consider the function f of x"                               | Write "f(x) ="
 14.64 | 1501.70  | "x squared minus 9"                                          | Write numerator x^2-9
 16.06 | 1503.12  | "over x minus 3"                                             | fraction bar + denominator x-3
 18.42 | 1505.48  | "let x equal 3"                                              | Write "f(3) ="
 22.76 | 1509.82  | "9 minus 9"                                                  | numerator 9-9                    [SPOKEN, not on board]
 23.86 | 1510.92  | "over 3 minus 3"                                             | bar + denominator 3-3            [SPOKEN, not on board]
 25.62 | 1512.68  | "or 0 over 0"                                                | "= 0/0"
 40.54 | 1527.60  | "that 0 over 0 form is when x is 3"                          | Indicate 0/0
 44.64 | 1531.70  | "in a neighborhood of 3"                                     | label c -> 3 on the number line
 46.18 | 1533.24  | "but not equal to 3 itself"                                  | Indicate the point 3
 50.52 | 1537.58  | "pick any number x in this interval"                         | sample point x in the interval   [ILLUSTRATION]
 51.32 | 1538.38  | "this interval"                                              | Indicate the interval
 54.82 | 1541.88  | "f of x can be written this way"                             | Write f(x) = (x+3)(x-3)/(x-3)
 58.40 | 1545.46  | "as long as x is not equal to 3"                             | Write "x != 3"                   [SPOKEN, not on board]
 60.82 | 1547.88  | "cancel x minus 3 from numerator"                            | strike numerator (x-3)
 62.02 | 1549.08  | "and denominator"                                            | strike denominator (x-3)
 64.24 | 1551.30  | "we can't divide by 0"                                       | Indicate 0/0
 69.42 | 1556.48  | "f of x is perfectly well defined"                           | "= x+3"                           [ILLUSTRATION, not on board]
 75.14 | 1562.20  | "concept of a deleted neighborhood"                          | Indicate title
 77.22 | 1564.28  | "everything is fine in this whole neighborhood"              | Indicate the interval; sample x fades
 80.70 | 1567.76  | "except for 3 itself"                                        | Indicate the point 3
 84.14 | 1571.20  | "let's just delete that point"                               | point 3 becomes a hollow dot (removed)
 85.80 | 1572.86  | "And that's called a deleted neighborhood"                   | Write key wording + gold box (key result)
 88.22 | 1575.28  | (start of segment 15)                                        | end

Off-board (to report): the intermediate 9-9 / 3-3 (spoken), the condition x != 3 (spoken), the
simplified "= x+3" (implied by "cancel", not written), the sample point x, and the key wording
"the whole neighborhood except 3 itself" (paraphrase of "everything is fine in this whole
neighborhood except for 3 itself").

Revised after review (2026-12-24); this overrides the table above:
- everything is centred; the neighborhood line stands under the calculations;
- f(3) = 0/0 is erased at 54.1, the other calculations at 73.7; the line then takes the centre;
- "we can't divide by 0" now points at the denominator x-3.
"""

import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "assets"))
from manim import *
from charte import *

T0 = 1487.06      # absolute start of the sequence in audio.mp3
DURATION = 88.22  # 1575.28 - 1487.06


def hollow(position, color=OBJ1):
    """Point exclu : rond creux (meme style que seg10-seg13)."""
    return Circle(radius=0.1, color=color, stroke_width=3,
                  fill_color=BLACK, fill_opacity=1).move_to(position)


def frac(num, den, size=F_MAIN):
    """Fraction construite a la main (numerateur, barre, denominateur) pour animer chaque piece."""
    n = num if isinstance(num, Mobject) else formula(num, size=size)
    d = den if isinstance(den, Mobject) else formula(den, size=size)
    w = max(n.width, d.width) + 0.12
    bar = Line(LEFT * w / 2, RIGHT * w / 2, color=INK, stroke_width=2.5)
    n.next_to(bar, UP, buff=0.1)
    d.next_to(bar, DOWN, buff=0.1)
    return VGroup(n, bar, d)


class Lecture02Seg14(Scene):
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
        hl = dict(color=BUILD, scale_factor=1.08)

        # 1487.06 "The next important concept": clear the board
        self.cue(0.00, 1.00, *[FadeOut(m) for m in others(self, head)])

        # 1489.86 "connected with neighborhoods": a neighborhood of c, under the calculations
        YN, HW = -1.75, 1.6
        A, C3, B2 = (np.array([x, YN, 0]) for x in (-HW, 0.0, HW))
        nl = Line(np.array([-3.0, YN, 0]), np.array([3.0, YN, 0]), color=MUTED, stroke_width=W_AXIS)
        tk = lambda p: Line(p + DOWN * 0.1, p + UP * 0.1, color=MUTED, stroke_width=W_AXIS)
        tC, tA, tB = tk(C3), tk(A), tk(B2)
        stretch = Line(A, B2, color=OBJ1, stroke_width=8)
        hA, hB = hollow(A), hollow(B2)
        cdot = point(C3, INK).scale(1.3)
        lc = formula("c", size=F_LABEL).next_to(C3, DOWN, buff=0.2)
        self.cue(2.80, 3.80, *[FadeIn(m) for m in (nl, tC, tA, tB, stretch, hA, hB, cdot, lc)])

        # 1492.32 "a deleted neighborhood"
        head2 = Tex("Deleted neighborhoods", font_size=F_TITLE, color=GOLD_T).to_edge(UP, buff=0.4)
        self.cue(5.26, 6.26, ReplacementTransform(head, head2))

        # ---- The example (board 4, left half, top), centred ----
        fx_l = formula("f(x)=", size=F_MAIN)
        fx_r = frac("x^2-9", "x-3")
        fx = VGroup(fx_l, fx_r).arrange(RIGHT, buff=0.15)
        fx.move_to(np.array([0, 1.9, 0]))
        # 1500.12 "consider the function f of x" / "x squared minus 9" / "over x minus 3"
        self.cue(13.06, 14.06, Write(fx_l))
        self.cue(14.64, 15.84, Write(fx_r[0]))
        self.cue(16.06, 17.16, Create(fx_r[1]), Write(fx_r[2]))

        f3_l = formula("f(3)=", size=F_MAIN)
        f3_m = frac("9-9", "3-3")
        f3_e = formula("=", size=F_MAIN)
        f3_r = frac("0", "0")
        f3 = VGroup(f3_l, f3_m, f3_e, f3_r).arrange(RIGHT, buff=0.15)
        f3.move_to(np.array([0, 0.25, 0]))
        # 1505.48 "let x equal 3"
        self.cue(18.42, 19.42, Write(f3_l))
        # 1509.82 "9 minus 9" / 1510.92 "over 3 minus 3" / 1512.68 "or 0 over 0"
        self.cue(22.76, 23.76, Write(f3_m[0]))
        self.cue(23.86, 25.06, Create(f3_m[1]), Write(f3_m[2]))
        self.cue(25.62, 26.62, Write(f3_e), Write(f3_r))
        # 1527.60 "the only time you get that 0 over 0 form is when x is 3"
        self.cue(40.54, 41.54, Indicate(f3_r, **hl))

        # ---- Neighborhood of 3 ----
        l3 = formula("3", size=F_LABEL).move_to(lc)
        # 1531.70 "in a neighborhood of 3"
        self.cue(44.64, 45.44, ReplacementTransform(lc, l3))
        # 1533.24 "but not equal to 3 itself"
        self.cue(46.18, 47.28, Indicate(VGroup(cdot, l3), **hl))
        # 1537.58 "pick any number x" (sample point: illustration)
        XS = C3 + LEFT * 0.65
        xdot = point(XS, OBJ2).scale(1.2)
        xl = formula("x", size=F_LABEL, color=OBJ2).next_to(XS, UP, buff=0.18)
        self.cue(50.52, 51.22, FadeIn(xdot, scale=1.5), FadeIn(xl))
        # 1538.38 "in this interval other than 3 itself"
        self.cue(51.32, 52.52, Indicate(stretch, color=OBJ2, scale_factor=1.04))

        # 1541.88 "f of x can be written this way"
        fa_l = formula("f(x)=", size=F_MAIN)
        fa_n = formula("(x+3)", "(x-3)", size=F_MAIN)
        fa_r = frac(fa_n, "(x-3)")
        fa = VGroup(fa_l, fa_r).arrange(RIGHT, buff=0.15)
        fs = formula("=x+3", size=F_MAIN).next_to(fa_r, RIGHT, buff=0.2)
        VGroup(fa, fs).move_to(np.array([0, 0.35, 0]))
        # f(3) = 0/0 is no longer discussed
        self.cue(54.10, 54.60, FadeOut(f3))
        self.cue(54.82, 56.82, Write(fa_l), Write(fa_r[0]), Create(fa_r[1]), Write(fa_r[2]))
        # 1545.46 "as long as x is not equal to 3" (condition: spoken, not on board)
        neq = formula(r"x\neq 3", size=F_BODY, color=MUTED).next_to(fa, DOWN, buff=0.2).match_x(fa_r)
        self.cue(58.40, 59.40, Write(neq))
        # 1547.88 "cancel x minus 3 from numerator" / 1549.08 "and denominator"
        mk_strike = lambda m: Line(m.get_corner(DL) + LEFT * 0.04, m.get_corner(UR) + RIGHT * 0.04,
                                   color=WRONG, stroke_width=4)
        s1, s2 = mk_strike(fa_n[1]), mk_strike(fa_r[2])
        self.cue(60.82, 61.62, Create(s1))
        self.cue(62.02, 62.82, Create(s2))
        # 1551.30 "we can't divide by 0"
        self.cue(64.24, 65.24, Indicate(VGroup(fa_r[2], s2), color=WRONG, scale_factor=1.1))
        # 1556.48 "f of x is perfectly well defined" (simplified line: not written on the board)
        self.cue(69.42, 70.62, Write(fs))

        # the calculations are over: the deleted neighborhood takes the centre
        line = VGroup(nl, tC, tA, tB, stretch, hA, hB, cdot, l3, xdot, xl)
        up = np.array([0, 2.75, 0])
        self.cue(73.70, 74.30, *[FadeOut(m) for m in (fx, fa, neq, s1, s2, fs)])
        self.cue(74.30, 75.10, line.animate.shift(up))
        C3 = C3 + up
        # 1562.20 "this is what motivates the concept of a deleted neighborhood"
        self.cue(75.14, 76.14, Indicate(head2, color=GOLD_T, scale_factor=1.06))
        # 1564.28 "everything is fine in this whole neighborhood"
        self.cue(77.22, 78.62, Indicate(stretch, color=OBJ2, scale_factor=1.04))
        self.cue(78.68, 79.18, FadeOut(xdot), FadeOut(xl))
        # 1567.76 "except for 3 itself"
        self.cue(80.70, 81.50, Indicate(VGroup(cdot, l3), **hl))
        # 1571.20 "let's just delete that point"
        h3 = hollow(C3)
        self.cue(84.14, 84.94, ReplacementTransform(cdot, h3))

        # 1572.86 "And that's called a deleted neighborhood" (key result)
        q1 = Tex("Deleted neighborhood of $3$:", font_size=F_BODY, color=INK)
        q2 = Tex(r"the whole neighborhood", font_size=F_BODY, color=INK)
        q3 = Tex(r"except $3$ itself", font_size=F_BODY, color=INK)
        words = VGroup(q1, q2, q3).arrange(DOWN, buff=0.18)
        words.next_to(VGroup(nl, l3), DOWN, buff=0.45)
        kb = SurroundingRectangle(VGroup(nl, tA, tB, hA, hB, l3, words), color=GOLD_T, stroke_width=W_FRAME, buff=0.35)
        self.cue(85.80, 87.70, Write(words), Create(kb))

        self.head = head2
        self.keep = SimpleNamespace(stretch=stretch)
        self.until(DURATION)
