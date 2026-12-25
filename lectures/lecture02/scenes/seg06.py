"""
Lecture 2, sequences 9-10 - One-to-one functions; 1:1 and onto vs 1:1 not onto.
Board 2 (left half only): work/boards/tableau2.png.
Source: work/audio.mp3, [592.24 s, 775.46 s], target duration 183.22 s.
Times below are local: t_local = t_abs - 592.24 (faster-whisper word timestamps, work/timestamps.json).

local   | abs     | spoken cue                                                       | visual action
  0.00  | 592.24  | "Now, a second feature that one talks about"                     | final state of seg05 on screen
  5.56  | 597.80  | "in no way is connected with onto-ness"                          | Indicate "Onto" in the title
  9.60  | 601.84  | "independent feature, is something which is called"              | FadeOut the whole onto example
 11.84  | 604.08  | "called a one-to-one function."                                  | Title -> "One-to-one functions"
 22.72  | 614.96  | "defined on my set A."                                           | Create circle A, label A
 27.76  | 620.00  | "f maps a1"                                                      | dot a1, label a1
 29.08  | 621.32  | "into a particular element of B"                                 | circle B, then dot + arrow a1 -> B
 33.10  | 625.34  | "and it maps a2 into a particular element of B."                 | dot a2, then arrow a2 -> B
 44.72  | 636.96  | "f of a1 and f of a2 will be different elements of B."           | labels f(a1), f(a2); Indicate both images
 54.44  | 646.68  | "two distinct elements of A will have distinct images in B."     | Indicate a1, a2 then f(a1), f(a2)
 63.00  | 655.24  | "the two different elements of A have the same image in B."      | red arrow a2 -> f(a1) (board: darker stroke)
 84.82  | 677.06  | "look at the image rather than the domain."                      | Indicate circle B, then circle A
 90.62  | 682.86  | "if two different elements can map into the same element"        | Indicate a1, a2, then f(a1)
 98.38  | 690.62  | "when we look at the image ... which of these two elements"      | Indicate f(a1), then a1 and a2
106.64  | 698.88  | "no two different elements in A can have the same image in B"    | Write f(a1)=f(a2) -?-> a1=a2
113.66  | 705.90  | "notice what this thing here says."                              | Indicate the formula
117.48  | 709.72  | "This is the image of a1." / "This is the image of a2."           | underline f(a1), then f(a2)
121.26  | 713.50  | "If a1 and a2 have the same image, then ... the same element."   | Indicate left side, then a1=a2; gold box
128.36  | 720.60  | "as I show you over here, it doesn't have to happen"             | Indicate the red arrow, FadeOut at 131.0
132.18  | 724.42  | "the function is called one-to-one."                             | Indicate "One-to-one" in the title
135.76  | 728.00  | "here is a picture I've drawn in which a function is one-to-one" | Lower diagram: circles, f, x marks, arrows
146.08  | 738.32  | "f is both one-to-one"                                           | Write caption "1:1"
147.78  | 740.02  | "no two elements in A have the same image in B"                  | Indicate the three images in B
150.58  | 742.82  | "and secondly, it also happened to be onto here."                | Write "and onto"
156.76  | 749.00  | "no element of B was left out by f."                             | Indicate the images in B (green)
162.14  | 754.38  | "if I do this"                                                   | Create the two circled elements in B
164.78  | 757.02  | "the function from A to B is still one-to-one."                  | Indicate "1:1"
168.12  | 760.36  | "No two different elements in A have the same image in B."       | Indicate the arrows
172.48  | 764.72  | "the function is no longer onto"                                 | Caption -> "1:1, not onto"
175.62  | 767.86  | "elements in B which are not mapped into under f"                | Indicate the circled elements (red)
183.22  | 775.46  | (start of segment 07: "Now, what is nice")                       | end

Differences from the board (to report):
- Layout: formula across the top, upper board diagram on the left, lower board diagram on the right.
- The red arrow a2 -> f(a1) (two elements, same image) reconstructs the darker, half-erased stroke of the
  upper board diagram; it is removed once one-to-one is defined.
- Captions "1:1 and onto" / "1:1, not onto" under the lower diagram are spoken only (not on the board).
- The lower diagram is first drawn without the two circled elements ("1:1 and onto" state), which are
  added on "if I do this"; the board shows only the final state.

Revised after review (2026-12-24); this overrides the table above:
- one diagram at a time, centred: the first is erased at 134.3, the second takes its place;
- same image: the blue arrow a2 -> f(a2) and the label f(a2) are erased with the red arrow;
- the rule uses an implication sign; "?" and the two underlines leave when it is boxed;
- captions say "One-to-one", not "1:1".
"""

import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "assets"))
from manim import *
from charte import *

T0 = 592.24         # absolute start of the sequence in audio.mp3
DURATION = 183.22   # 775.46 - 592.24


def fn_arrow(start, end, color=OBJ1, angle=-0.35):
    """Fleche courbe (bombee vers le haut) d'un element de A vers un element de B."""
    return CurvedArrow(start, end, angle=angle, color=color, stroke_width=3, tip_length=0.18)


class Lecture02Seg06(Scene):
    def until(self, t):
        """Attend jusqu'au temps local t (s), cale sur la table des reperes."""
        dt = t - self.renderer.time
        if dt > 1 / 60:
            self.wait(dt)

    def cue(self, start, end, *anims):
        self.until(start)
        self.play(*anims, run_time=end - start)

    def construct(self):
        # ---- Final state of seg05 ----
        prev = final_state(__file__, 5)
        self.add(*prev.mobjects)
        head2 = prev.head

        # ---- A second, independent feature ----
        # 597.80 "in no way is connected with onto-ness"
        self.cue(5.56, 6.56, Indicate(head2[0], color=GOLD_T, scale_factor=1.15))
        # 601.84 "independent feature, is something which is called"
        self.cue(9.60, 10.10, *[FadeOut(m) for m in others(self, head2)])
        head3 = Tex(r"\underline{One-to-one}", r" functions", font_size=F_TITLE, color=GOLD_T)
        head3.to_edge(UP, buff=0.4)
        # 604.08 "called a one-to-one function."
        self.cue(11.84, 13.04, FadeTransform(head2, head3))

        # ---- Upper board diagram: a1, a2 in A, their images in B ----
        r = 1.15
        cA1, cB1 = np.array([-2.0, -0.75, 0]), np.array([2.0, -0.75, 0])
        uA = Circle(radius=r, color=INK, stroke_width=W_CURVE - 1).move_to(cA1)
        uB = Circle(radius=r, color=INK, stroke_width=W_CURVE - 1).move_to(cB1)
        uLA = formula("A").next_to(uA, UP, buff=0.15)
        uLB = formula("B").next_to(uB, UP, buff=0.15)
        pa1, pa2 = cA1 + np.array([0.1, 0.42, 0]), cA1 + np.array([0.1, -0.42, 0])
        pb1, pb2 = cB1 + np.array([-0.5, 0.42, 0]), cB1 + np.array([-0.5, -0.42, 0])
        da1, da2, db1, db2 = (point(p, INK) for p in (pa1, pa2, pb1, pb2))
        la1 = formula("a_1", size=F_LABEL).next_to(da1, LEFT, buff=0.12)
        la2 = formula("a_2", size=F_LABEL).next_to(da2, LEFT, buff=0.12)
        lb1 = formula("f(a_1)", size=F_LABEL).next_to(db1, RIGHT, buff=0.1)
        lb2 = formula("f(a_2)", size=F_LABEL).next_to(db2, RIGHT, buff=0.1)
        arr1 = fn_arrow(pa1 + RIGHT * 0.12, pb1 + LEFT * 0.12)
        arr2 = fn_arrow(pa2 + RIGHT * 0.12, pb2 + LEFT * 0.12)
        same = fn_arrow(pa2 + RIGHT * 0.12, pb1 + np.array([-0.11, -0.06, 0]), color=WRONG, angle=0.3)

        # 614.96 "defined on my set A."
        self.cue(22.72, 24.04, Create(uA), FadeIn(uLA))
        # 620.00 "f maps a1"
        self.cue(27.76, 28.36, FadeIn(da1), FadeIn(la1))
        # 621.32 "into a particular element of B"
        self.cue(29.08, 30.28, Create(uB), FadeIn(uLB))
        self.cue(30.50, 32.22, FadeIn(db1), Create(arr1))
        # 625.34 "and it maps a2 into a particular element of B."
        self.cue(33.10, 33.70, FadeIn(da2), FadeIn(la2))
        self.cue(34.00, 35.54, FadeIn(db2), Create(arr2))

        # ---- Possibility 1: distinct images ----
        # 636.96 "f of a1 and f of a2 will be different elements of B."
        self.cue(44.72, 45.72, Write(lb1))
        self.cue(47.72, 48.72, Write(lb2))
        self.cue(49.72, 51.10, LaggedStart(Indicate(VGroup(db1, lb1), color=OBJ2, scale_factor=1.3),
                                           Indicate(VGroup(db2, lb2), color=OBJ2, scale_factor=1.3),
                                           lag_ratio=0.4))
        # 646.68 "two distinct elements of A will have distinct images in B."
        self.cue(54.44, 55.80, LaggedStart(Indicate(VGroup(da1, la1), color=OBJ2, scale_factor=1.3),
                                           Indicate(VGroup(da2, la2), color=OBJ2, scale_factor=1.3),
                                           lag_ratio=0.4))
        self.cue(56.82, 58.10, LaggedStart(Indicate(VGroup(db1, lb1), color=OBJ2, scale_factor=1.3),
                                           Indicate(VGroup(db2, lb2), color=OBJ2, scale_factor=1.3),
                                           lag_ratio=0.4))

        # ---- Possibility 2: same image (darker stroke of the board) ----
        # 655.24 "the two different elements of A have the same image in B."
        # a2 keeps a single image: its blue arrow and the label f(a2) leave
        self.cue(63.00, 65.00, FadeOut(arr2, run_time=0.5), FadeOut(lb2, run_time=0.5), Create(same, run_time=2.0))
        self.cue(68.32, 69.32, Indicate(VGroup(db1, lb1), color=WRONG, scale_factor=1.3))

        # ---- Motivation: looking at the image ----
        # 677.06 "look at the image rather than the domain."
        self.cue(84.82, 85.82, Indicate(VGroup(uB, uLB), color=BUILD, scale_factor=1.05))
        self.cue(86.64, 87.64, Indicate(VGroup(uA, uLA), color=MUTED, scale_factor=1.05))
        # 682.86 "if two different elements can map into the same element in the image"
        self.cue(90.62, 91.88, LaggedStart(Indicate(VGroup(da1, la1), color=WRONG, scale_factor=1.3),
                                           Indicate(VGroup(da2, la2), color=WRONG, scale_factor=1.3),
                                           lag_ratio=0.4))
        self.cue(93.36, 94.58, Indicate(VGroup(db1, lb1), color=WRONG, scale_factor=1.3))
        # 690.62 "when we look at the image, we have no way of knowing which of these two elements"
        self.cue(98.38, 99.38, Indicate(VGroup(db1, lb1), color=BUILD, scale_factor=1.3))
        self.cue(101.36, 102.64, LaggedStart(Indicate(VGroup(da1, la1), color=BUILD, scale_factor=1.3),
                                             Indicate(VGroup(da2, la2), color=BUILD, scale_factor=1.3),
                                             lag_ratio=0.4))

        # ---- The definition: f(a1) = f(a2) -?-> a1 = a2 ----
        rule = MathTex(r"f(a_1)", r"=", r"f(a_2)", r"\;\Longrightarrow\;", r"a_1", r"=", r"a_2",
                       font_size=F_MAIN, color=INK)
        rule.move_to(np.array([0, 1.8, 0]))
        ask = formula("?", size=F_BODY).next_to(rule[3], UP, buff=0.12)
        ul1 = Line(rule[0].get_corner(DL), rule[0].get_corner(DR), color=INK, stroke_width=2).shift(DOWN * 0.1)
        ul2 = Line(rule[2].get_corner(DL), rule[2].get_corner(DR), color=INK, stroke_width=2).shift(DOWN * 0.1)
        rule_box = boxed(rule)
        # 698.88 "if it should turn out that no two different elements in A can have the same image in B"
        self.cue(106.64, 109.40, Write(rule), Write(ask))
        # 705.90 "notice what this thing here says."
        self.cue(113.66, 114.82, Indicate(rule, color=GOLD_T, scale_factor=1.06))
        # 709.06 "This is the image of a1."
        self.cue(117.48, 118.28, Create(ul1))
        # 711.14 "This is the image of a2."
        self.cue(119.12, 119.92, Create(ul2))
        # 713.50 "If a1 and a2 have the same image,"
        self.cue(121.26, 123.02, Indicate(VGroup(rule[0:3], ul1, ul2), color=BUILD, scale_factor=1.08))
        # 715.88 "then they must be the same element."
        self.cue(123.64, 125.14, Indicate(rule[3], color=BUILD, scale_factor=1.15),
                 Indicate(rule[4:7], color=OBJ2, scale_factor=1.15))
        self.cue(125.64, 126.64, Create(rule_box), FadeOut(VGroup(ul1, ul2, ask)))

        # 720.60 "as I show you over here, it doesn't have to happen"
        self.cue(128.70, 129.90, Indicate(same, color=WRONG, scale_factor=1.1))
        # 722.98 "if that happens,"
        self.cue(131.00, 131.50, FadeOut(same), FadeIn(arr2), FadeIn(lb2))
        # 724.42 "the function is called one-to-one."
        self.cue(132.18, 133.66, Indicate(head3[0], color=GOLD_T, scale_factor=1.05))

        # ---- Lower board diagram: 1:1 and onto, then 1:1 not onto ----
        # the first diagram leaves, the second one takes its place at the centre
        self.cue(134.30, 134.80, *[FadeOut(m) for m in others(self, head3, rule, rule_box)])
        cA2, cB2 = cA1, cB1
        lA = Circle(radius=r, color=INK, stroke_width=W_CURVE - 1).move_to(cA2)
        lB = Circle(radius=r, color=INK, stroke_width=W_CURVE - 1).move_to(cB2)
        lLA = formula("A").next_to(lA, UP, buff=0.15)
        lLB = formula("B").next_to(lB, UP, buff=0.15)
        lf = formula("f", color=OBJ1).move_to(np.array([(cA2[0] + cB2[0]) / 2, lLA.get_y(), 0]))
        yy = [0.5, 0.0, -0.5]
        xA = VGroup(*[MathTex(r"\times", font_size=F_BODY, color=INK).move_to(cA2 + np.array([-0.1, y, 0]))
                      for y in yy])
        xB = VGroup(*[MathTex(r"\times", font_size=F_BODY, color=INK).move_to(cB2 + np.array([-0.4, y, 0]))
                      for y in yy])
        larr = VGroup(*[fn_arrow(xA[i].get_right() + RIGHT * 0.08, xB[i].get_left() + LEFT * 0.08, angle=-0.25)
                        for i in range(3)])
        extra = VGroup(*[Circle(radius=0.13, color=WRONG, stroke_width=3).move_to(cB2 + np.array([0.45, y, 0]))
                         for y in yy[1:]])

        cap = Tex(r"One-to-one", r" and onto", font_size=F_BODY, color=INK)
        cap[0].set_color(OBJ2)
        cap.move_to(np.array([(cA2[0] + cB2[0]) / 2, -2.4, 0]))
        cap2 = Tex(r"One-to-one", r", ", r"not onto", font_size=F_BODY, color=INK)
        cap2[0].set_color(OBJ2)
        cap2[2].set_color(WRONG)
        cap2.move_to(cap)

        # 728.00 "here is a picture I've drawn"
        self.cue(135.76, 137.16, Create(lA), Create(lB), FadeIn(lLA), FadeIn(lLB))
        # 729.82 "in which a function is one-to-one."
        self.cue(137.30, 139.08, FadeIn(xA), FadeIn(xB), FadeIn(lf),
                 LaggedStart(*[Create(a) for a in larr], lag_ratio=0.25))
        # 738.32 "my function f is both one-to-one"
        self.cue(146.08, 146.88, Write(cap[0]))
        # 740.02 "no two elements in A have the same image in B"
        self.cue(147.94, 149.92, LaggedStart(*[Indicate(x, color=OBJ2, scale_factor=1.6) for x in xB],
                                             lag_ratio=0.3))
        # 742.82 "and secondly, it also happened to be onto here."
        self.cue(154.04, 155.28, Write(cap[1]))
        # 749.00 "no element of B was left out by f."
        self.cue(156.76, 158.42, LaggedStart(*[Indicate(x, color=OBJ2, scale_factor=1.6) for x in xB],
                                             lag_ratio=0.3))
        # 754.38 "if I do this"
        self.cue(162.14, 163.34, LaggedStart(*[Create(c) for c in extra], lag_ratio=0.4))
        # 757.02 "the function from A to B is still one-to-one."
        self.cue(166.88, 167.88, Indicate(cap[0], color=OBJ2, scale_factor=1.3))
        # 760.36 "No two different elements in A have the same image in B."
        self.cue(168.36, 170.82, LaggedStart(*[Indicate(a, color=OBJ1, scale_factor=1.1) for a in larr],
                                             lag_ratio=0.3))
        # 764.72 "the function is no longer onto"
        self.cue(172.48, 173.68, TransformMatchingTex(cap, cap2))
        # 767.86 "elements in B which are not mapped into under f by elements of A."
        self.cue(175.62, 177.42, LaggedStart(*[Indicate(c, color=WRONG, scale_factor=1.6) for c in extra],
                                             lag_ratio=0.4))
        self.cue(180.22, 181.72, Indicate(xA, color=OBJ1, scale_factor=1.3))

        self.head = head3
        ends = [(xA[i].get_right() + RIGHT * 0.08, xB[i].get_left() + LEFT * 0.08) for i in range(3)]
        self.keep = SimpleNamespace(rule=VGroup(rule, rule_box), r=r, cA=cA2, cB=cB2, lA=lA, lB=lB, lLA=lLA, lLB=lLB,
                                    lf=lf, xA=xA, xB=xB, larr=larr, extra=extra, cap2=cap2, ends=ends)
        self.until(DURATION)
