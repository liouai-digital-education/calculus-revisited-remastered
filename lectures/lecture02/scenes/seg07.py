"""
Lecture 2, sequence 11 - The inverse function (reversing the arrowheads); why it needs 1:1 and onto.
ON NO BOARD: the whole passage is spoken only; every drawing below is illustration built from the
seg06 diagrams.
Source: work/audio.mp3, [775.46 s, 875.40 s], target duration 99.94 s.
Times below are local: t_local = t_abs - 775.46 (faster-whisper word timestamps, work/timestamps.json).

local  | abs     | spoken cue                                                        | visual action
  0.00 | 775.46  | "Now, what is nice"                                               | final state of seg06 on screen
  0.66 | 776.12  | "what is nice, of course"                                         | FadeOut formula + upper diagram
  3.54 | 779.00  | "both one-to-one and onto"                                        | FadeOut red circles, caption -> "1:1 and onto"
  8.98 | 784.44  | "which I'll call g, from B to A"                                  | Write "g: B -> A" (top)
 13.08 | 788.54  | "reversing the arrowheads here."                                  | blue f arrows -> reversed green g arrows, f -> g
 17.84 | 793.30  | "if the function is both one-to-one and onto"                     | Indicate caption
 20.50 | 795.96  | "by reversing the arrowheads"                                     | Indicate g arrows
 24.36 | 799.82  | "I do get a function from B to A."                                | Indicate "g: B -> A"
 27.14 | 802.60  | "This function is called the inverse function"                    | Write "1:1 and onto => inverse function g: B -> A";
       |         |                                                                   | title -> "Inverse functions"
 30.18 | 805.64  | "will play a very important role"                                 | gold box
 38.66 | 814.12  | "if the function is not both one-to-one and onto"                 | Indicate "1:1 and onto" (red)
 49.12 | 824.58  | "If we include these being in here"                               | arrows back to f, red circles back, caption -> "1:1, not onto"
 52.18 | 827.64  | "suppose we reverse the arrowheads now."                          | f arrows -> g arrows again
 54.12 | 829.58  | "Look at B."                                                      | Indicate circle B
 55.62 | 831.08  | "What is the domain of g?"                                        | Indicate g
 59.70 | 835.16  | "every element of B has to be assigned to something in A by g"   | Indicate g arrows
 64.72 | 840.18  | "But look at these two elements over here."                       | Indicate red circles
 67.00 | 842.46  | "g doesn't act on those at all."                                  | Indicate red circles again
 74.58 | 850.04  | "you haven't defined the new function on your whole domain"       | Write "g not defined on all of B"
 78.70 | 854.16  | "In another sense, if the function was not one-to-one"            | left diagram: A {a1, a2}, B {b}, label f
 83.58 | 859.04  | "suppose this happened."                                          | blue arrows a1 -> b, a2 -> b
 85.10 | 860.56  | "So f was not one-to-one."                                        | Write caption "not 1:1"
 88.66 | 864.12  | "reverse your arrowheads"                                         | arrows -> reversed red arrows, f -> g (red)
 90.36 | 865.82  | "notice that the element here in B"                               | Indicate b
 93.66 | 869.12  | "is assigned to two different elements in A"                      | Indicate a1, a2
 96.44 | 871.90  | "and we agreed that we wouldn't allow that to happen."            | Cross + "Non well-defined" (as seg02)
 99.94 | 875.40  | (start of segment 08: "OK, so far so good.")                      | end

Everything here is off-board (to report): the title "Inverse functions", the reversed green g arrows, labels g, "g: B -> A",
the boxed result, "g not defined on all of B", the many-to-one diagram (A = {a1, a2}, B = {b}),
its reversed red arrows, the cross and "Non well-defined" (wording reused from seg02).

Revised after review (2026-12-24); this overrides the table above:
- one diagram at a time, centred: the first is erased at 77.9, the second takes its place;
- "One-to-one" is written in full.
"""

import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "assets"))
from manim import *
from charte import *

T0 = 775.46        # absolute start of the sequence in audio.mp3
DURATION = 99.94   # 875.40 - 775.46


def fn_arrow(start, end, color=OBJ1, angle=-0.35):
    """Fleche courbe (bombee vers le haut) d'un element de A vers un element de B."""
    return CurvedArrow(start, end, angle=angle, color=color, stroke_width=3, tip_length=0.18)


def rev_arrow(start, end, color=OBJ2, angle=-0.35):
    """Meme arc que fn_arrow(start, end, angle), pointe inversee (de end vers start)."""
    return CurvedArrow(end, start, angle=-angle, color=color, stroke_width=3, tip_length=0.18)


class Lecture02Seg07(Scene):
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
        k = prev.keep
        head3, r, cA1, cB1 = prev.head, k.r, k.cA, k.cB
        lA, lB, lLA, lLB, lf, xB = k.lA, k.lB, k.lLA, k.lLB, k.lf, k.xB
        larr, extra, cap2, ends = k.larr, k.extra, k.cap2, k.ends
        cap = Tex(r"One-to-one", r" and onto", font_size=F_BODY, color=INK)
        cap[0].set_color(OBJ2)
        cap.move_to(cap2)

        # ---- Back to the 1:1 and onto picture ----
        # 776.12 "what is nice, of course"
        self.cue(0.66, 1.16, FadeOut(k.rule))
        # 779.00 "both one-to-one and onto"
        self.cue(3.54, 4.74, FadeOut(extra), TransformMatchingTex(cap2, cap))

        # ---- The inverse g: B -> A by reversing the arrowheads ----
        res = Tex(r"One-to-one and onto", r" $\Rightarrow$ ", r"inverse function ", r"$g\colon B\to A$",
                  font_size=F_MAIN, color=INK)
        res[3].set_color(OBJ2)
        res.move_to(np.array([0, 1.8, 0]))
        res_box = boxed(res)
        g_top = res[3].copy().move_to(np.array([0, 1.8, 0]))
        lg = formula("g", color=OBJ2).move_to(lf)
        garr = VGroup(*[rev_arrow(s, e, angle=-0.25) for s, e in ends])

        # 784.44 "which I'll call g, from B to A"
        self.cue(8.98, 10.94, Write(g_top))
        # 788.54 "by essentially reversing the arrowheads here."
        self.cue(13.08, 14.68, FadeOut(larr), FadeIn(garr), FadeTransform(lf, lg))
        # 793.30 "if the function is both one-to-one and onto"
        self.cue(17.84, 19.04, Indicate(cap, color=OBJ2, scale_factor=1.15))
        # 795.96 "by reversing the arrowheads"
        self.cue(20.50, 21.90, LaggedStart(*[Indicate(a, color=OBJ2, scale_factor=1.1) for a in garr],
                                           lag_ratio=0.3))
        # 799.82 "I do get a function from B to A."
        self.cue(24.36, 25.56, Indicate(g_top, color=OBJ2, scale_factor=1.15))
        # 802.60 "This function is called the inverse function"
        head4 = Tex(r"\underline{Inverse}", r" functions", font_size=F_TITLE, color=GOLD_T)
        head4.to_edge(UP, buff=0.4)
        self.cue(27.14, 28.94, g_top.animate.move_to(res[3]), Write(res[0:3]), FadeTransform(head3, head4))
        self.remove(g_top)
        self.add(res)
        # 805.64 "and will play a very important role"
        self.cue(30.18, 31.18, Create(res_box))

        # ---- Not onto: g is not defined on all of B ----
        # 814.12 "if the function is not both one-to-one and onto"
        self.cue(38.66, 40.06, Indicate(res[0], color=WRONG, scale_factor=1.1))
        larr2 = VGroup(*[fn_arrow(s, e, angle=-0.25) for s, e in ends])
        lf2 = formula("f", color=OBJ1).move_to(lf)
        extra2 = extra.copy()
        cap3 = cap2.copy()
        # 824.58 "If we include these being in here"
        self.cue(49.12, 50.72, FadeOut(garr), FadeIn(larr2), FadeTransform(lg, lf2),
                 LaggedStart(*[Create(c) for c in extra2], lag_ratio=0.4), TransformMatchingTex(cap, cap3))
        garr2 = VGroup(*[rev_arrow(s, e, angle=-0.25) for s, e in ends])
        lg2 = formula("g", color=OBJ2).move_to(lf)
        # 827.64 "suppose we reverse the arrowheads now."
        self.cue(52.18, 53.58, FadeOut(larr2), FadeIn(garr2), FadeTransform(lf2, lg2))
        # 829.58 "Look at B."
        self.cue(54.12, 55.12, Indicate(VGroup(lB, lLB), color=BUILD, scale_factor=1.05))
        # 831.08 "What is the domain of g?"
        self.cue(55.62, 56.82, Indicate(lg2, color=OBJ2, scale_factor=1.4))
        # 835.16 "every element of B has to be assigned to something in A by g"
        self.cue(59.70, 61.70, LaggedStart(*[Indicate(VGroup(xB[i], garr2[i]), color=OBJ2, scale_factor=1.1)
                                             for i in range(3)], lag_ratio=0.3))
        # 840.18 "But look at these two elements over here."
        self.cue(64.72, 66.02, LaggedStart(*[Indicate(c, color=WRONG, scale_factor=1.6) for c in extra2],
                                           lag_ratio=0.4))
        # 842.46 "g doesn't act on those at all."
        self.cue(67.00, 68.40, LaggedStart(*[Indicate(c, color=WRONG, scale_factor=1.6) for c in extra2],
                                           lag_ratio=0.4))
        undef = Tex(r"$g$ not defined on all of $B$", font_size=F_BODY, color=WRONG)
        undef.move_to(np.array([0, -2.85, 0]))
        # 850.04 "you haven't defined the new function on your whole domain here."
        self.cue(74.58, 76.08, Write(undef))
        self.cue(76.50, 77.70, Indicate(VGroup(lB, lLB), color=WRONG, scale_factor=1.05))

        # ---- Not 1:1: an element of B gets two images under g ----
        # the first diagram leaves, the second one takes its place at the centre
        self.cue(77.90, 78.40, *[FadeOut(m) for m in others(self, head4, res, res_box)])
        pa1, pa2 = cA1 + np.array([0.1, 0.42, 0]), cA1 + np.array([0.1, -0.42, 0])
        nA = Circle(radius=r, color=INK, stroke_width=W_CURVE - 1).move_to(cA1)
        nB = Circle(radius=r, color=INK, stroke_width=W_CURVE - 1).move_to(cB1)
        nLA = formula("A").next_to(nA, UP, buff=0.15)
        nLB = formula("B").next_to(nB, UP, buff=0.15)
        nf = formula("f", color=OBJ1).move_to(np.array([(cA1[0] + cB1[0]) / 2, nLA.get_y(), 0]))
        pb = cB1 + np.array([-0.2, 0.0, 0])
        na1, na2, nb = point(pa1, INK), point(pa2, INK), point(pb, INK)
        nla1 = formula("a_1", size=F_LABEL).next_to(na1, LEFT, buff=0.12)
        nla2 = formula("a_2", size=F_LABEL).next_to(na2, LEFT, buff=0.12)
        nlb = formula("b", size=F_LABEL).next_to(nb, RIGHT, buff=0.12)
        nends = [(pa1 + RIGHT * 0.12, pb + np.array([-0.12, 0.04, 0])),
                 (pa2 + RIGHT * 0.12, pb + np.array([-0.12, -0.04, 0]))]
        narr = VGroup(fn_arrow(*nends[0], angle=-0.3), fn_arrow(*nends[1], angle=0.3))
        nrev = VGroup(rev_arrow(*nends[0], color=WRONG, angle=-0.3),
                      rev_arrow(*nends[1], color=WRONG, angle=0.3))
        ng = formula("g", color=WRONG).move_to(nf)
        ncap = Tex(r"Not one-to-one", font_size=F_BODY, color=WRONG)
        ncap.move_to(np.array([(cA1[0] + cB1[0]) / 2, -2.4, 0]))
        cross = Cross(nrev, stroke_color=WRONG, stroke_width=5, scale_factor=0.3).move_to((cA1 + cB1) / 2)
        bad = body(r"$\times$ Non well-defined", WRONG).move_to(np.array([0, -2.85, 0]))

        # 854.16 "In another sense, if the function was not one-to-one when you started"
        self.cue(78.70, 80.10, Create(nA), Create(nB), FadeIn(nLA), FadeIn(nLB), FadeIn(nf),
                 FadeIn(VGroup(na1, na2, nb, nla1, nla2, nlb)))
        # 859.04 "suppose this happened."
        self.cue(83.58, 84.98, LaggedStart(*[Create(a) for a in narr], lag_ratio=0.4))
        # 860.56 "So f was not one-to-one."
        self.cue(85.10, 86.30, Write(ncap))
        # 864.12 "when you try to reverse your arrowheads"
        self.cue(88.66, 90.06, FadeOut(narr), FadeIn(nrev), FadeTransform(nf, ng))
        # 865.82 "notice that the element here in B"
        self.cue(90.36, 91.56, Indicate(VGroup(nb, nlb), color=WRONG, scale_factor=1.5))
        # 869.12 "is assigned to two different elements in A"
        self.cue(93.66, 95.06, LaggedStart(Indicate(VGroup(na1, nla1), color=WRONG, scale_factor=1.4),
                                           Indicate(VGroup(na2, nla2), color=WRONG, scale_factor=1.4),
                                           lag_ratio=0.4))
        # 871.90 "and we agreed that we wouldn't allow that to happen."
        self.cue(96.44, 97.74, Create(cross), Write(bad))

        self.head = head4
        self.keep = SimpleNamespace(circles=VGroup(nA, nB))
        self.until(DURATION)
