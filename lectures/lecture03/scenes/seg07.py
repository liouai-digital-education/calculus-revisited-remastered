"""
Lecture 3, sequence 7 - Circle diagrams: reversing the arrowheads requires one-to-one and onto.
Board 2 (left, top): circles A and B, 4 crosses each, f: A1->B2, A2->B4, A3->B1, A4->B3;
[dark chalk] the reversed arrowheads and an extra cross in B without arrow ("not onto").
Source: work/audio.mp3, [587.18 s, 683.78 s], target duration 96.60 s.
Times below are local: t_local = t_abs - 587.18 (faster-whisper word timestamps, work/timestamps.json).

local  | abs    | spoken cue                                                   | visual action
  0.00 | 587.18 | "However"                                                    | FadeOut the content of seg06
  3.40 | 590.58 | "with the circle diagrams that we used in our last lecture"  | Create circles A, B, then crosses
 13.20 | 600.38 | "unless our function"                                        | f and its blue arrows
 15.40 | 602.58 | "is both one-to-one and onto"                                | Write "One-to-one and onto"
 33.12 | 620.30 | "If f is a function from a to b"                             | Indicate the arrows
 38.30 | 625.48 | "reversing the input and the output"                         | Indicate A, B
 43.02 | 630.20 | "we reverse the sense of our arrows"                         | blue arrows -> reversed green, f -> f^-1
 49.20 | 636.38 | "if we had a function from a to b"                           | back to the blue arrows
 51.20 | 638.38 | "which was not onto"                                         | extra cross in B; Write "Not onto"
 53.92 | 641.10 | "when we reverse the arrow heads"                            | reversed green arrows
 56.60 | 643.78 | "not defined on all of b"                                    | Indicate the extra cross
 62.00 | 649.18 | "would not exist because it would not be defined on all of b"| Write "=> f^-1 not defined on all of B"
 67.00 | 654.18 | "Secondly"                                                   | crosses and arrows leave
 68.90 | 656.08 | "two different elements went into the same element of b"     | new crosses, blue arrows, two to one
 73.80 | 660.98 | "when we reversed the arrow heads"                           | reversed arrows, two of them red
 75.70 | 662.88 | "would not be single-valued"                                 | Write "=> f^-1 not single-valued"
 81.00 | 668.18 | "not be a well-defined function"                             | Indicate the element with two arrows
 84.00 | 671.18 | "So in other words"                                          | crosses, arrows, caption leave
 85.20 | 672.38 | "for the inverse to exist, it must be ... one-to-one and onto" | Write the result
 91.20 | 678.38 | "And as an example of that, this ... diagram"                | gold box; the diagram of the board
 96.60 | 683.78 | (start of segment 08)                                        | end

Off-board (to report): the many-to-one diagram (only gestured by Gross), the captions "One-to-one and
onto", "Not onto", "f^-1 not defined on all of B", "Not one-to-one", "f^-1 not single-valued" and the
boxed implication (all spoken).
Slip handled: "f is not defined on all of b" (643.70 s) is said of the inverse; the caption says f^-1.
"""

import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "assets"))
from manim import *
from charte import *

T0 = 587.18        # absolute start of the sequence in audio.mp3
DURATION = 96.60   # 683.78 - 587.18

F_PAIRS = [(0, 1), (1, 3), (2, 0), (3, 2)]   # board: A1->B2, A2->B4, A3->B1, A4->B3


class Lecture03Seg07(Scene):
    def until(self, t):
        """Attend jusqu'au temps local t (s), cale sur la table des reperes."""
        dt = t - self.renderer.time
        if dt > 1 / 60:
            self.wait(dt)

    def cue(self, start, end, *anims):
        self.until(start)
        self.play(*anims, run_time=end - start)

    def construct(self):
        # ---- Final state of seg06 ----
        prev = final_state(__file__, 6)
        self.add(*prev.mobjects)
        head = prev.head
        self.cue(0.00, 0.50, *[FadeOut(m) for m in others(self, head)])

        # ---- Circles A and B ----
        r, cy = 1.6, 0.25
        cA, cB = np.array([-2.7, cy, 0]), np.array([2.7, cy, 0])
        ys = (0.93, 0.31, -0.31, -0.93)

        def cross_at(p, color=INK):
            return formula(r"\times", color=color).move_to(p)

        def disc(c, name):
            circle = Circle(radius=r, color=INK, stroke_width=W_CURVE - 1).move_to(c)
            return VGroup(circle, formula(name).next_to(circle, UP, buff=0.15))

        def arrow(p, q, color):
            """Fleche droite d'une croix vers une autre, sans les toucher."""
            return Arrow(p, q, buff=0.22, color=color, stroke_width=3.5, tip_length=0.2)

        def arrows(starts, ends, pairs, color):
            return VGroup(*[arrow(starts[i].get_center(), ends[j].get_center(), color) for i, j in pairs])

        def reversal(old, new):
            """L'ancien jeu de fleches s'efface, le nouveau pousse dans l'autre sens."""
            return Succession(FadeOut(old, run_time=0.5),
                              AnimationGroup(*[GrowArrow(a) for a in new], run_time=1.2))

        dA, dB = disc(cA, "A"), disc(cB, "B")
        xA = VGroup(*[cross_at(cA + UP * y) for y in ys])
        xB = VGroup(*[cross_at(cB + UP * y + LEFT * 0.15) for y in ys])
        f_arr = arrows(xA, xB, F_PAIRS, OBJ1)
        f_pos = np.array([0, dA[1].get_y(), 0])

        def name_f():
            return formula("f", color=OBJ1, size=F_MAIN).move_to(f_pos)

        def name_g():
            return formula("f^{-1}", color=OBJ2, size=F_MAIN).move_to(f_pos)

        def inverse_arrows():
            return arrows(xB, xA, [(j, i) for i, j in F_PAIRS], OBJ2)

        def caption(*parts, color=INK):
            return Tex(*parts, font_size=F_BODY, color=color).move_to(np.array([0, -2.1, 0]))

        # 591.02 "the circle diagrams that we used in our last lecture."
        self.cue(3.40, 5.20, Create(dA[0]), Create(dB[0]), FadeIn(dA[1]), FadeIn(dB[1]))
        self.cue(5.20, 6.60, LaggedStart(*[FadeIn(x) for x in (*xA, *xB)], lag_ratio=0.15))
        # 600.60 "unless our function is both one-to-one and onto"
        lf = name_f()
        self.cue(13.20, 15.20, FadeIn(lf), LaggedStart(*[GrowArrow(a) for a in f_arr], lag_ratio=0.3))
        good = caption("One-to-one", " and onto")
        self.cue(15.40, 17.40, Write(good))
        self.cue(26.80, 27.30, FadeOut(good))
        # 620.30 "If f is a function from a to b"
        self.cue(33.12, 35.00, LaggedStart(*[Indicate(a, color=INK, scale_factor=1) for a in f_arr],
                                           lag_ratio=0.25))
        # 624.60 "defined by reversing the input and the output"
        self.cue(38.30, 40.60, LaggedStart(Indicate(dA, color=INK, scale_factor=1.05),
                                           Indicate(dB, color=INK, scale_factor=1.05), lag_ratio=0.7))
        # 630.20 "we reverse the sense of our arrows, we reverse which end the arrow head goes on."
        g_arr, lg = inverse_arrows(), name_g()
        self.cue(43.02, 45.30, reversal(f_arr, g_arr), Succession(FadeOut(lf), FadeIn(lg)))

        # ---- Not onto ----
        # 636.58 "if we had a function from a to b which was not onto"
        f_arr2, lf2 = arrows(xA, xB, F_PAIRS, OBJ1), name_f()
        self.cue(49.20, 50.60, reversal(g_arr, f_arr2), Succession(FadeOut(lg), FadeIn(lf2)))
        extra = cross_at(cB + np.array([0.85, 0.0, 0]), WRONG)
        no_onto = caption("Not onto", color=WRONG)
        self.cue(51.20, 53.00, FadeIn(extra, scale=2), Write(no_onto))
        # 641.10 "when we reverse the arrow heads"
        g_arr2, lg2 = inverse_arrows(), name_g()
        self.cue(53.92, 55.70, reversal(f_arr2, g_arr2), Succession(FadeOut(lf2), FadeIn(lg2)))
        # 643.78 "not defined on all of b."
        self.cue(56.60, 58.20, Indicate(extra, color=WRONG, scale_factor=1.8))
        # 649.64 "would not exist because it would not be defined on all of b."
        undef = caption("Not onto", r" $\Rightarrow$ ", r"$f^{-1}$", " not defined on all of $B$")
        undef[0].set_color(WRONG)
        undef[2].set_color(OBJ2)
        self.cue(62.00, 62.80, ReplacementTransform(no_onto[0], undef[0]))
        self.cue(62.80, 65.60, Write(undef[1:]))

        # ---- Not one-to-one ----
        # 654.52 "Secondly, if two different elements went into the same element of b"
        self.cue(67.00, 67.50, *[FadeOut(m) for m in (xA, xB, extra, g_arr2, lg2, undef)])
        yA = VGroup(*[cross_at(cA + UP * y) for y in ys])
        yB = VGroup(*[cross_at(cB + UP * y) for y in (0.62, -0.31, -0.93)])
        pairs = [(0, 0), (1, 0), (2, 1), (3, 2)]
        h_arr, lf3 = arrows(yA, yB, pairs, OBJ1), name_f()
        self.cue(67.60, 68.60, FadeIn(yA), FadeIn(yB), FadeIn(lf3))
        self.cue(68.90, 70.60, LaggedStart(*[GrowArrow(a) for a in h_arr[:2]], lag_ratio=0.5))
        no_one = caption("Not one-to-one", color=WRONG)
        self.cue(71.10, 72.70, LaggedStart(*[GrowArrow(a) for a in h_arr[2:]], lag_ratio=0.3), Write(no_one))
        # 660.98 "when we reversed the arrow heads"
        k_arr = arrows(yB, yA, [(j, i) for i, j in pairs], OBJ2)
        k_arr[:2].set_color(WRONG)
        lg3 = name_g()
        self.cue(73.80, 75.60, reversal(h_arr, k_arr), Succession(FadeOut(lf3), FadeIn(lg3)))
        # 662.82 "the resulting function would not be single-valued."
        multi = caption("Not one-to-one", r" $\Rightarrow$ ", r"$f^{-1}$", " not single-valued")
        multi[0].set_color(WRONG)
        multi[2].set_color(OBJ2)
        self.cue(75.70, 76.40, ReplacementTransform(no_one[0], multi[0]))
        self.cue(76.40, 78.60, Write(multi[1:]))
        # 668.36 "be a well-defined function."
        self.cue(81.00, 82.60, Indicate(yB[0], color=WRONG, scale_factor=1.6),
                 Indicate(k_arr[:2], color=INK, scale_factor=1))

        # ---- Conclusion, with the diagram of the board ----
        # 671.30 "So in other words, for the inverse to exist"
        self.cue(84.00, 84.50, *[FadeOut(m) for m in (yA, yB, k_arr, lg3, multi)])
        res = Tex("$f^{-1}$", " exists", r" $\Rightarrow$ ", "$f$", " is one-to-one and onto", font_size=F_MAIN)
        res[0].set_color(OBJ2)
        res[3].set_color(OBJ1)
        res.move_to(np.array([0, -2.3, 0]))
        self.cue(85.20, 86.80, Write(res[:2]))
        # 675.26 "that the original function is both one-to-one and onto."
        self.cue(88.00, 90.80, Write(res[2:]))
        # 679.54 "And as an example of that, this is what this diagram here represents."
        box = boxed(res)
        self.cue(91.20, 92.10, Create(box))
        zA = VGroup(*[cross_at(x.get_center()) for x in xA])
        zB = VGroup(*[cross_at(x.get_center()) for x in xB])
        lf4, f_arr4 = name_f(), arrows(zA, zB, F_PAIRS, OBJ1)
        self.cue(92.30, 92.90, FadeIn(zA), FadeIn(zB), FadeIn(lf4))
        self.cue(92.90, 94.90, LaggedStart(*[GrowArrow(a) for a in f_arr4], lag_ratio=0.3))

        self.head = head
        self.keep = SimpleNamespace(dA=dA, dB=dB, xA=zA, xB=zB, arr=f_arr4, lf=lf4, res=VGroup(res, box))
        self.until(DURATION)
