"""
Lecture 3, sequence 8 - f(a) = b, g(b) = a; domain and image exchange; listing the domain first.
Board 2 (left): circles A, B with f: A1->B2, A2(a)->B4(b), A3->B1, A4->B3; f(a)=b; g(b)=a, f^-1(b)=a;
dom f = Im f^-1 = A; Im f = dom f^-1 = B; second diagram, B on the left, A on the right, g=f^-1:
B1->A3, B2->A1, B3->A4, B4(b)->A2(a). He then strikes out the four letters A, B, B, A.
Source: work/audio.mp3, [683.78 s, 834.68 s], target duration 150.90 s.
Times below are local: t_local = t_abs - 683.78 (faster-whisper word timestamps, work/timestamps.json).

local  | abs    | spoken cue                                                   | visual action
  0.20 | 683.98 | "And to make sure that we can read this all right"           | result leaves; diagram stays centred
  2.90 | 686.68 | "a typical element of capital A"                             | a
  5.30 | 689.08 | "a typical element of capital B"                             | b
  8.40 | 692.18 | (just before the formulas)                                   | diagram shrinks to the left half
  9.76 | 693.54 | "f of a equals b"                                            | Write f(a) = b
 12.60 | 696.38 | "the image of a under f is b"                                | highlight the arrow a -> b
 20.50 | 704.28 | "when I reverse the arrow heads"                             | green arrows, f -> g
 22.50 | 706.28 | "g of b equals a"                                            | Write g(b) = a
 25.00 | 708.78 | "g is what I'm calling f inverse"                            | g -> g = f^-1; Write f^-1(b) = a
 28.90 | 712.68 | "the domain of f is equal to the image of f inverse"         | Write dom f = Im f^-1
 33.20 | 716.98 | "and that's a"                                               | = A ; Indicate A
 34.60 | 718.38 | "The image of f is the same as the domain of f inverse"      | Write Im f = dom f^-1
 38.00 | 721.78 | "and that's b"                                               | = B ; Indicate B
 40.00 | 723.78 | "the question is this"                                       | formulas leave; diagram back to the centre
 44.00 | 727.78 | "use the same diagram"                                       | blue f arrows
 49.30 | 733.08 | "sort of to reverse the arrow heads"                         | green arrows again
 62.60 | 746.38 | "a function from b to a"                                     | Write f^-1 : B -> A
 66.00 | 749.78 | "why don't we list b first?"                                 | blue f arrows, diagram still centred
 68.30 | 752.08 | (just before the second diagram)                             | f diagram shrinks to the left half
 69.70 | 753.48 | "Here are the elements of b"                                 | second diagram: circle B on the left
 71.50 | 755.28 | "Here are the elements of a"                                 | circle A on the right
 81.40 | 765.18 | "the first element listed in b"                              | Indicate B1 in the f diagram
 83.60 | 767.38 | "comes from the third element listed in a"                   | highlight A3 -> B1
 88.00 | 771.78 | "make up the inverse function"                               | label g = f^-1
 90.00 | 773.78 | "capitalize on this by writing the same thing"               | B1 -> A3, then the other arrows
100.30 | 784.08 | "couldn't see these labels"                                  | the letters disappear
105.20 | 788.98 | "the first set was called a domain"                          | "domain" over the first circles
107.60 | 791.38 | "the second set was called the image"                        | "image" over the second circles
113.00 | 796.78 | "they wouldn't look anything at all alike"                   | Indicate f, then g = f^-1
126.10 | 809.88 | "first two elements ... crisscross"                          | highlight arrows 1, 2 of f^-1
130.20 | 813.98 | "the second two elements ... crisscross"                     | highlight arrows 3, 4 of f^-1
135.30 | 819.08 | "it's the second and third that crisscross"                  | highlight arrows 2, 3 of f
138.30 | 822.08 | "the first and fourth ... don't intersect"                   | highlight arrows 1, 4 of f
142.60 | 826.38 | "look at this ... diagram, and compare it with this diagram" | Indicate one name, then the other
150.90 | 834.68 | (start of segment 09)                                        | end

Off-board (to report): f^-1 : B -> A and the words "domain", "image" over the circles (all spoken).
The board strikes the letters out; here they disappear. The two diagrams stand side by side (board: one
above the other).
"""

import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "assets"))
from manim import *
from charte import *

T0 = 683.78         # absolute start of the sequence in audio.mp3
DURATION = 150.90   # 834.68 - 683.78

F_PAIRS = [(0, 1), (1, 3), (2, 0), (3, 2)]   # board: A1->B2, A2->B4, A3->B1, A4->B3
G_PAIRS = [(0, 2), (1, 0), (2, 3), (3, 1)]   # board: B1->A3, B2->A1, B3->A4, B4->A2


class Lecture03Seg08(Scene):
    def until(self, t):
        """Attend jusqu'au temps local t (s), cale sur la table des reperes."""
        dt = t - self.renderer.time
        if dt > 1 / 60:
            self.wait(dt)

    def cue(self, start, end, *anims):
        self.until(start)
        self.play(*anims, run_time=end - start)

    def construct(self):
        # ---- Final state of seg07 ----
        prev = final_state(__file__, 7)
        self.add(*prev.mobjects)
        head, k = prev.head, prev.keep

        CY = 0.1

        def diagram(cx, s, left, right):
            """Deux cercles et leurs croix ; s = 1 au centre, 0.69 dans une moitie d'ecran."""
            out = SimpleNamespace(cx=cx, s=s)
            for side, name, sign in (("l", left, -1), ("r", right, 1)):
                c = np.array([cx + sign * 2.7 * s, CY, 0])
                circle = Circle(radius=1.6 * s, color=INK, stroke_width=W_CURVE - 1).move_to(c)
                shift = LEFT * 0.15 * s if name == "B" else ORIGIN
                marks = VGroup(*[formula(r"\times").move_to(c + UP * y * s + shift)
                                 for y in (0.93, 0.31, -0.31, -0.93)])
                setattr(out, "d" + side, VGroup(circle, formula(name).next_to(circle, UP, buff=0.15)))
                setattr(out, "x" + side, marks)
            out.top = np.array([cx, out.dl[1].get_y() + 0.05, 0])
            return out

        def arrows(starts, ends, pairs, color):
            return VGroup(*[Arrow(starts[i].get_center(), ends[j].get_center(), buff=0.22, color=color,
                                  stroke_width=3.5, tip_length=0.2) for i, j in pairs])

        def back(d):
            return arrows(d.xr, d.xl, [(j, i) for i, j in F_PAIRS], OBJ2)

        def reversal(old, new):
            return Succession(FadeOut(old, run_time=0.5),
                              AnimationGroup(*[GrowArrow(a) for a in new], run_time=1.2))

        def top_f(d):
            return formula("f", color=OBJ1, size=F_MAIN).move_to(d.top)

        def top_g(d):
            return formula("g", "=", "f^{-1}", color=OBJ2, size=F_MAIN).move_to(d.top)

        def letter(name, mark, side):
            return formula(name).next_to(mark, side, buff=0.14)

        def flash(*marked):
            """Mise en couleur temporaire, sans changement de taille."""
            return [m.animate(rate_func=there_and_back_with_pause).set_color(BUILD) for m in marked]

        # ---- Notation ----
        self.cue(0.20, 0.70, FadeOut(k.res))
        S = diagram(0, 1, "A", "B")
        arr_s, nf_s = arrows(S.xl, S.xr, F_PAIRS, OBJ1), top_f(S)
        self.cue(0.80, 2.00, *[ReplacementTransform(a, b) for a, b in (
            (k.dA, S.dl), (k.dB, S.dr), (k.xA, S.xl), (k.xB, S.xr), (k.arr, arr_s), (k.lf, nf_s))])
        # 686.12 "singled out a typical element of capital A, a typical element of capital B."
        la_s, lb_s = letter("a", S.xl[1], LEFT), letter("b", S.xr[3], RIGHT)
        self.cue(2.90, 4.10, Write(la_s))
        self.cue(5.30, 6.50, Write(lb_s))
        # the formulas are about to come on the right
        L = diagram(-3.5, 0.69, "A", "B")
        arr, nf = arrows(L.xl, L.xr, F_PAIRS, OBJ1), top_f(L)
        la, lb = letter("a", L.xl[1], LEFT), letter("b", L.xr[3], RIGHT)
        self.cue(8.40, 9.60, *[ReplacementTransform(a, b) for a, b in (
            (S.dl, L.dl), (S.dr, L.dr), (S.xl, L.xl), (S.xr, L.xr), (arr_s, arr), (nf_s, nf),
            (la_s, la), (lb_s, lb))])

        def fact(y, lhs, *rhs):
            """Ligne de la colonne de droite, alignee sur son premier signe egal."""
            m = formula(*lhs, "=", *rhs, size=F_MAIN)
            for part in m:
                if part.get_tex_string() == "f":
                    part.set_color(OBJ1)
                elif part.get_tex_string() in ("g", "f^{-1}"):
                    part.set_color(OBJ2)
            return m.shift(np.array([3.05, y, 0]) - m[len(lhs)].get_center())

        e1 = fact(1.75, ("f", "(a)"), "b")
        e2 = fact(0.95, ("g", "(b)"), "a")
        e3 = fact(0.15, ("f^{-1}", "(b)"), "a")
        e4 = fact(-0.85, (r"\text{dom }", "f"), r"\text{Im }", "f^{-1}", "=", "A")
        e5 = fact(-1.65, (r"\text{Im }", "f"), r"\text{dom }", "f^{-1}", "=", "B")
        # 693.54 "f of a equals b"
        self.cue(9.76, 11.40, Write(e1))
        # 695.36 "that the image of a under f is b."
        self.cue(12.60, 14.60, *flash(la, lb, arr[1]))
        # 704.72 "when I reverse the arrow heads"
        rev, ng = back(L), top_g(L)
        g_only = ng[0].copy().move_to(L.top)
        self.cue(20.50, 22.30, reversal(arr, rev), Succession(FadeOut(nf), FadeIn(g_only)))
        # 706.30 "g of b equals a"
        self.cue(22.50, 24.00, Write(e2))
        # 708.78 "and g is what I'm calling f inverse."
        self.cue(25.00, 26.10, ReplacementTransform(g_only, ng[0]), FadeIn(ng[1:]))
        self.cue(26.20, 27.80, Write(e3))
        # 712.60 "the domain of f is equal to the image of f inverse, and that's a."
        self.cue(28.90, 32.60, Write(e4[:5]))
        self.cue(33.20, 34.30, Write(e4[5:]), Indicate(L.dl, color=BUILD, scale_factor=1.0))
        # 718.00 "The image of f is the same as the domain of f inverse, and that's b."
        self.cue(34.50, 37.60, Write(e5[:5]))
        self.cue(37.90, 39.10, Write(e5[5:]), Indicate(L.dr, color=BUILD, scale_factor=1.0))

        # ---- The same diagram, arrowheads reversed ----
        # 723.18 "And now, what the question is is this."
        self.cue(40.00, 40.50, FadeOut(e1, e2, e3, e4, e5))
        C = diagram(0, 1, "A", "B")
        rev_c, ng_c = back(C), top_g(C)
        la_c, lb_c = letter("a", C.xl[1], LEFT), letter("b", C.xr[3], RIGHT)
        self.cue(40.60, 41.80, *[ReplacementTransform(a, b) for a, b in (
            (L.dl, C.dl), (L.dr, C.dr), (L.xl, C.xl), (L.xr, C.xr), (rev, rev_c), (ng, ng_c),
            (la, la_c), (lb, lb_c))])
        # 727.22 "use the same diagram"
        arr_c, nf_c = arrows(C.xl, C.xr, F_PAIRS, OBJ1), top_f(C)
        self.cue(44.00, 45.60, reversal(rev_c, arr_c), Succession(FadeOut(ng_c), FadeIn(nf_c)))
        # 733.12 "sort of to reverse the arrow heads."
        rev_c2, ng_c2 = back(C), top_g(C)
        self.cue(49.30, 51.30, reversal(arr_c, rev_c2), Succession(FadeOut(nf_c), FadeIn(ng_c2)))
        # 746.56 "that's a function from b to a"
        typ = formula("f^{-1}", r"\colon", "B", r"\to", "A", size=F_MAIN).move_to(np.array([0, -2.1, 0]))
        typ[0].set_color(OBJ2)
        self.cue(62.60, 64.40, Write(typ))

        # ---- The domain listed first ----
        # 749.64 "why don't we list b first?"
        arr_c2, nf_c2 = arrows(C.xl, C.xr, F_PAIRS, OBJ1), top_f(C)
        self.cue(66.00, 67.70, FadeOut(typ, run_time=0.5), reversal(rev_c2, arr_c2),
                 Succession(FadeOut(ng_c2, run_time=0.5), FadeIn(nf_c2, run_time=0.8)))
        P = diagram(-3.5, 0.69, "A", "B")
        la_p, lb_p = letter("a", P.xl[1], LEFT), letter("b", P.xr[3], RIGHT)
        arr_p, nf_p = arrows(P.xl, P.xr, F_PAIRS, OBJ1), top_f(P)
        self.cue(68.30, 69.60, *[ReplacementTransform(a, b) for a, b in (
            (C.dl, P.dl), (C.dr, P.dr), (C.xl, P.xl), (C.xr, P.xr), (la_c, la_p), (lb_c, lb_p),
            (arr_c2, arr_p), (nf_c2, nf_p))])
        # 753.68 "Here are the elements of b. Here are the elements of a"
        Q = diagram(3.5, 0.69, "B", "A")
        lb_q, la_q = letter("b", Q.xl[3], LEFT), letter("a", Q.xr[1], RIGHT)
        self.cue(69.70, 71.20, Create(Q.dl[0]), FadeIn(Q.dl[1]), FadeIn(Q.xl), FadeIn(lb_q))
        self.cue(71.50, 73.00, Create(Q.dr[0]), FadeIn(Q.dr[1]), FadeIn(Q.xr), FadeIn(la_q))
        # 764.48 "notice that the first element listed in b"
        self.cue(81.00, 82.80, Indicate(P.xr[0], color=BUILD, scale_factor=1.6))
        # 766.62 "comes from the third element listed in a."
        self.cue(83.20, 86.40, *flash(P.xr[0], arr_p[2], P.xl[2]))
        # 771.42 "make up the inverse function"
        arr_q, ng_q = arrows(Q.xl, Q.xr, G_PAIRS, OBJ2), top_g(Q)
        self.cue(88.00, 89.30, FadeIn(ng_q))
        # 773.82 "capitalize on this by writing the same thing."
        self.cue(90.00, 91.20, GrowArrow(arr_q[0]))
        self.cue(91.20, 93.80, LaggedStart(*[GrowArrow(a) for a in arr_q[1:]], lag_ratio=0.5))

        # ---- Without the labels ----
        # 784.08 "couldn't see these labels"
        names = [P.dl[1], P.dr[1], Q.dl[1], Q.dr[1]]
        self.cue(100.30, 101.80, *[FadeOut(m) for m in (*names, la_p, lb_p, la_q, lb_q)])
        for d in (P.dl, P.dr, Q.dl, Q.dr):
            d.remove(d[1])

        def over(word, circle):
            m = body(word, MUTED)
            m.move_to(circle).set_y(P.top[1])
            return m.shift(UP * (P.top[1] - 0.05 - m[0][2].get_center()[1]))

        # 788.84 "the first set was called a domain"
        dom1, dom2 = over("domain", P.dl), over("domain", Q.dl)
        self.cue(104.90, 106.20, FadeIn(dom1), FadeIn(dom2))
        # 791.18 "the second set was called the image."
        im1, im2 = over("image", P.dr), over("image", Q.dr)
        self.cue(107.40, 108.70, FadeIn(im1), FadeIn(im2))
        # 797.36 "they wouldn't look anything at all alike."
        self.cue(113.60, 116.00, AnimationGroup(*flash(arr_p, arr_q)))
        # 809.86 "the first two elements in here to sort of crisscross"
        self.cue(125.90, 129.40, *flash(arr_q[0], arr_q[1], Q.xl[0], Q.xl[1]))
        # 813.28 "and the second two elements of here, crisscross."
        self.cue(130.00, 133.00, *flash(arr_q[2], arr_q[3], Q.xl[2], Q.xl[3]))
        # 819.30 "it's the second and third that crisscross"
        self.cue(135.20, 138.00, *flash(arr_p[1], arr_p[2], P.xl[1], P.xl[2]))
        # 822.06 "and the first and fourth that don't intersect at all"
        self.cue(138.20, 141.20, *flash(arr_p[0], arr_p[3], P.xl[0], P.xl[3]))
        # 826.22 "look at this diagram, and compare it with this diagram"
        self.cue(143.00, 144.40, Indicate(nf_p, color=OBJ1, scale_factor=1.3))
        self.cue(145.20, 146.60, Indicate(ng_q, color=OBJ2, scale_factor=1.15))

        self.head = head
        self.keep = SimpleNamespace()
        self.until(DURATION)
