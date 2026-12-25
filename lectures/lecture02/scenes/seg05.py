"""
Lecture 2, sequences 7-8 - Onto functions (Range = Image) and the worked example
A = {1,2,3}, f(a) = 4a, B = {4,8,12}.
Board 1 (right half): work/boards/tableau1.png.
Source: work/audio.mp3, [398.12 s, 592.24 s], target duration 194.12 s.
Times below are local: t_local = t_abs - 398.12 (faster-whisper word timestamps, work/timestamps.json).

local   | abs     | spoken cue                                                    | visual action
  0.00  | 398.12  | "Now, in many places, including our text"                     | final state of seg04 on screen
  6.70  | 404.82  | "no distinction made between the image and the range."        | Indicate "Image" (column), then "range"
 12.02  | 410.14  | "the image and the range turn out to be quite the same thing" | Indicate C (ellipse), then circle B
 18.38  | 416.50  | "we call that a rather special type of function"              | FadeOut right column and definition box
 19.34  | 417.46  | "special type of function"                                    | General diagram moves up-left (reminder)
 21.88  | 420.00  | "the function from A to B"                                    | Indicate the arrows of f
 24.22  | 422.34  | "is said to be onto"                                          | Title "Functions" -> "Onto functions" (Onto underlined)
 25.84  | 423.96  | "if its image equals its range."                              | Write "Range = Image"
 32.26  | 430.38  | "The image equals the range."                                 | Gold box around "Range = Image"
 34.84  | 432.96  | "What does that mean, image equals the range?"                | Indicate the unused elements of B (red)
 36.64  | 434.76  | "Perhaps the best way to see this"                            | FadeOut the general diagram
 40.32  | 438.44  | "The example I have in mind is this."                         | Write "Example:"
 48.42  | 446.54  | "the set consisting of the numbers 1, 2, and 3."              | Write "A = {1,2,3}"
 55.86  | 453.98  | "defines a function explicitly on A"                          | Indicate A
 61.50  | 459.62  | "let f of a be 4a"                                            | Write "f(a) = 4a"
 64.08  | 462.20  | "for each a in set capital A."                                | Write ", a in A"
 68.52  | 466.64  | "They're 1, 2, and 3."                                        | Indicate {1,2,3}
 73.02  | 471.14  | "f of 1 is 4."                                                | Write "f(1)", then "= 4"
 76.12  | 474.24  | "f of 2, ... 4 times 2 is 8."                                 | Write "f(2) =", then "8" at 80.28
 81.66  | 479.78  | "And f of 3, ... 4 times 3 is 12."                            | Write "f(3) =", then "12" at 85.78
 87.14  | 485.26  | "Let me now invent a new set B."                              | Write "B = {"
 94.36  | 492.48  | "4, 8, and 12."                                               | Write 4, 8, 12 } on the words
 99.32  | 497.44  | "my function f from A to B."                                  | Write "f: A -> B"
108.32  | 506.44  | "uses up all of B."                                           | Indicate the line B = {4,8,12}
110.24  | 508.36  | "in terms of a diagram, here's A ... 1, 2, and 3"             | Create circle A, then 1, 2, 3 on the words
114.56  | 512.68  | "And here's B, ... 4, 8, and 12."                             | Create circle B, then 4, 8, 12 on the words
120.92  | 519.04  | "It maps 1 into 4, 2 into 8, 3 into 12."                      | Three arrows, one per phrase
132.06  | 530.18  | "but all of B is used up in this."                            | Indicate 4, 8, 12 in B (green)
136.56  | 534.68  | "the range of [f] and the image of [f] ... the same."         | Indicate "Range", "Image", then the equation
145.42  | 543.54  | "start with a set A and define a function on A."              | Indicate the lines A = ..., f(a) = 4a
149.22  | 547.34  | "we see what f of x is for each x in A"                       | Indicate f(1)=4, f(2)=8, f(3)=12
153.64  | 551.76  | "the collection of all those images, call that set B"         | Indicate the values 4, 8, 12, then line B
159.72  | 557.84  | "B will be both the range and the image of f."                | Indicate circle B, then "Range", "Image"
177.62  | 575.74  | "a function is called onto"                                   | Indicate "Onto" in the title
179.28  | 577.40  | "if the entire range is used up in the mapping"               | Indicate 4, 8, 12 in B (green)
182.44  | 580.56  | "elements of the range which are not used up as images"       | Write "Range != Image:"
187.28  | 585.40  | "simply called into, or not onto."                            | Write "into, or not onto"
191.68  | 589.80  | "this is the concept of what we mean by onto."                | Indicate "Range = Image"
194.12  | 592.24  | (start of segment 06: "Now, a second feature")                | end

Differences from the board (to report):
- The general A -> B diagram of seg04 is kept (moved up) during the definition of onto; the board
  shows only "Onto Functions" and "Range = Image" there.
- The arrow before "A = {1,2,3}" on the board (a pointer) is not reproduced.
- Example text in a left column and its diagram on the right (board: diagram under the text).
- "Range != Image: into, or not onto" is spoken only; neither "into" nor the inequality is on the board.
- The transcript slip "the range of B and the image of B" is shown as Range / Image of f.

Revised after review (2026-12-24); this overrides the table above:
- the general (non-onto) diagram is centred, then erased before "Range = Image" is written;
- "Range = Image" is not boxed; f(1), f(2), f(3) stand on one line;
- elements of A and B are dots with small values beside them.
"""

import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "assets"))
from manim import *
from charte import *

T0 = 398.12         # absolute start of the sequence in audio.mp3
DURATION = 194.12   # 592.24 - 398.12


def fn_arrow(start, end, color=OBJ1, angle=-0.35):
    """Fleche courbe (bombee vers le haut) d'un element de A vers un element de B."""
    return CurvedArrow(start, end, angle=angle, color=color, stroke_width=3, tip_length=0.18)


class Lecture02Seg05(Scene):
    def until(self, t):
        """Attend jusqu'au temps local t (s), cale sur la table des reperes."""
        dt = t - self.renderer.time
        if dt > 1 / 60:
            self.wait(dt)

    def cue(self, start, end, *anims):
        self.until(start)
        self.play(*anims, run_time=end - start)

    def construct(self):
        # ---- Final state of seg04 ----
        prev = final_state(__file__, 4)
        self.add(*prev.mobjects)
        k = prev.keep
        head, img1, rng, c_curve, lab_c = prev.head, k.img1, k.rng, k.c_curve, k.lab_c
        circ_b, lab_b, arrows = k.circ_b, k.lab_b, k.arrows

        # ---- Image and range, "no distinction" ----
        # 404.82 "between the image and the range."
        self.cue(6.70, 7.40, Indicate(img1[2], color=OBJ2, scale_factor=1.2))
        self.cue(7.48, 8.30, Indicate(rng[0][2:7], color=BUILD, scale_factor=1.2))
        # 410.14 "the image and the range turn out to be quite the same thing"
        self.cue(12.02, 13.62, LaggedStart(Indicate(VGroup(c_curve, lab_c), color=OBJ2, scale_factor=1.08),
                                           Indicate(VGroup(circ_b, lab_b), color=BUILD, scale_factor=1.05),
                                           lag_ratio=0.45))

        # ---- Onto: definition ----
        # 416.50 "we call that a rather special type of function"
        diagram = [m for m in others(self, head) if m.get_center()[0] < 1.6 and m.get_center()[1] < 0.3]
        rest = [m for m in others(self, head) if m not in diagram]
        self.cue(18.38, 18.88, *[FadeOut(m) for m in rest])
        # 417.46 "special type of function" : the general diagram stays as a reminder, centred
        self.cue(19.34, 20.84, *[m.animate.shift(np.array([2.0, 1.2, 0])) for m in diagram])
        # 420.00 "the function from A to B"
        self.cue(21.88, 23.08, Indicate(arrows, color=OBJ1, scale_factor=1.05))

        head2 = Tex(r"\underline{Onto}", r" functions", font_size=F_TITLE, color=GOLD_T)
        head2.to_edge(UP, buff=0.4)
        # 422.34 "is said to be onto"  (this diagram is not onto: it leaves before "Range = Image")
        self.cue(24.22, 25.22, FadeTransform(head, head2))
        self.cue(25.24, 25.74, *[FadeOut(m) for m in diagram])

        eq = Tex(r"Range", r" = ", r"Image", font_size=F_MAIN, color=INK)
        # 423.96 "if its image equals its range."
        self.cue(25.84, 27.64, Write(eq))
        # 430.38 "The image equals the range."
        self.cue(32.26, 33.40, Indicate(eq, color=GOLD_T, scale_factor=1.15))
        # 434.76 "Perhaps the best way to see this": make room for the example
        self.cue(36.64, 37.64, eq.animate.move_to(np.array([3.6, 1.85, 0])))

        # ---- Example: text column (left) ----
        ex0 = Tex(r"Example:", font_size=F_BODY, color=INK)
        exA = MathTex(r"A", r"=", r"\{1,2,3\}", font_size=F_BODY, color=INK)
        exf = MathTex(r"f(a)=4a", r",\ a\in A", font_size=F_BODY, color=INK)
        ex12 = MathTex(r"f(1)", r"=4", r",\ f(2)=", r"8", r",\ f(3)=", r"12",
                       font_size=F_BODY, color=INK)
        exB = MathTex(r"B=\{", r"4,", r"8,", r"12\}", font_size=F_BODY, color=INK)
        exmap = MathTex(r"f\colon", r"A\to B", font_size=F_BODY, color=INK)
        lines = VGroup(ex0, exA, exf, ex12, exB, exmap).arrange(DOWN, aligned_edge=LEFT, buff=0.42)
        lines.move_to(np.array([-3.3, 0, 0])).align_to(np.array([0, 2.45, 0]), UP)
        for m in lines[1:]:
            m.shift(RIGHT * 0.35)

        # 438.44 "The example I have in mind is this."
        self.cue(40.32, 41.32, Write(ex0))
        # 446.54 "the set consisting of the numbers 1, 2, and 3."
        self.cue(48.42, 50.42, Write(exA))
        # 453.98 "one defines a function explicitly on A"
        self.cue(55.86, 56.76, Indicate(exA[0], color=BUILD, scale_factor=1.4))
        # 459.62 "let f of a be 4a"
        self.cue(61.50, 63.10, Write(exf[0]))
        # 462.20 "for each a in set capital A."
        self.cue(64.08, 65.70, Write(exf[1]))
        # 466.64 "They're 1, 2, and 3."
        self.cue(68.52, 69.52, Indicate(exA[2], color=BUILD, scale_factor=1.2))
        # 471.14 "f of 1 is 4."
        self.cue(73.02, 73.58, Write(ex12[0]))
        self.cue(73.60, 74.30, Write(ex12[1]))
        # 474.24 "f of 2, see, it's what? 4 times 2 is 8."
        self.cue(76.12, 77.12, Write(ex12[2]))
        self.cue(80.28, 80.88, Write(ex12[3]))
        # 479.78 "And f of 3, that's what? 4 times 3 is 12."
        self.cue(81.66, 82.86, Write(ex12[4]))
        self.cue(85.78, 86.38, Write(ex12[5]))
        # 485.26 "Let me now invent a new set B."
        self.cue(87.14, 88.44, Write(exB[0]))
        # 492.48 "4, 8, and 12."
        self.cue(94.36, 94.86, Write(exB[1]))
        self.cue(94.88, 95.48, Write(exB[2]))
        self.cue(96.18, 96.88, Write(exB[3]))
        # 497.44 "my function f from A to B."
        self.cue(99.32, 102.32, Write(exmap))
        # 506.44 "uses up all of B."
        self.cue(108.32, 109.22, Indicate(exB, color=OBJ2, scale_factor=1.1))

        # ---- Example: diagram (right) ----
        cA, cB, rr = np.array([2.2, -0.45, 0]), np.array([5.0, -0.45, 0]), 1.05
        dA = Circle(radius=rr, color=INK, stroke_width=W_CURVE - 1).move_to(cA)
        dB = Circle(radius=rr, color=INK, stroke_width=W_CURVE - 1).move_to(cB)
        nA = formula("A").next_to(dA, DOWN, buff=0.15)
        nB = formula("B").next_to(dB, DOWN, buff=0.15)
        ys = [0.55, 0.0, -0.55]
        pA = [cA + np.array([0.2, y, 0]) for y in ys]
        pB = [cB + np.array([-0.2, y, 0]) for y in ys]
        elA = VGroup(*[VGroup(d := point(p, INK), formula(s, size=F_LABEL).next_to(d, LEFT, buff=0.14))
                       for s, p in zip("123", pA)])
        elB = VGroup(*[VGroup(d := point(p, INK), formula(s, size=F_LABEL).next_to(d, RIGHT, buff=0.14))
                       for s, p in zip(["4", "8", "12"], pB)])
        maparr = [fn_arrow(pA[i] + RIGHT * 0.12, pB[i] + LEFT * 0.12, angle=-0.25) for i in range(3)]

        # 508.36 "in terms of a diagram, you see here's A"
        self.cue(110.24, 111.44, Create(dA), FadeIn(nA))
        # 510.62 "1, 2, and 3."
        self.cue(112.50, 112.85, FadeIn(elA[0]))
        self.cue(112.88, 113.23, FadeIn(elA[1]))
        self.cue(113.36, 113.71, FadeIn(elA[2]))
        # 512.68 "And here's B"
        self.cue(114.56, 115.76, Create(dB), FadeIn(nB))
        # 514.62 "made up of 4, 8, and 12."
        self.cue(116.50, 116.90, FadeIn(elB[0]))
        self.cue(117.02, 117.42, FadeIn(elB[1]))
        self.cue(117.76, 118.16, FadeIn(elB[2]))
        # 519.04 "It maps 1 into 4, it maps 2 into 8, and it maps 3 into 12."
        self.cue(120.92, 122.12, Create(maparr[0]))
        self.cue(123.52, 124.72, Create(maparr[1]))
        self.cue(125.56, 126.86, Create(maparr[2]))
        # 530.18 "but all of B is used up in this."
        self.cue(132.06, 133.94, LaggedStart(*[Indicate(e, color=OBJ2, scale_factor=1.5) for e in elB],
                                             lag_ratio=0.3))
        # 534.68 "the range of [f] and the image of [f] ... happen to be the same."
        self.cue(136.56, 137.46, Indicate(eq[0], color=BUILD, scale_factor=1.2))
        self.cue(137.94, 138.84, Indicate(eq[2], color=OBJ2, scale_factor=1.2))
        self.cue(140.72, 141.62, Indicate(eq, color=GOLD_T, scale_factor=1.1))

        # ---- General point ----
        # 543.54 "where we start with a set A and define a function on A."
        self.cue(145.42, 146.42, Indicate(exA, color=BUILD, scale_factor=1.1))
        self.cue(146.54, 147.90, Indicate(exf, color=BUILD, scale_factor=1.1))
        # 547.34 "we see what f of x is for each x in A"
        self.cue(149.22, 151.20, Indicate(ex12, color=BUILD, scale_factor=1.06))
        # 551.76 "take the collection of all those images, call that set B."
        self.cue(153.64, 154.84, LaggedStart(Indicate(ex12[1][1], color=OBJ2, scale_factor=1.5),
                                             Indicate(ex12[3], color=OBJ2, scale_factor=1.5),
                                             Indicate(ex12[5], color=OBJ2, scale_factor=1.5),
                                             lag_ratio=0.3))
        self.cue(154.96, 155.96, Indicate(exB, color=OBJ2, scale_factor=1.1))
        # 557.84 "B will be both the range and the image of f."
        self.cue(159.72, 160.62, Indicate(VGroup(dB, nB), color=BUILD, scale_factor=1.05))
        self.cue(160.78, 163.10, LaggedStart(Indicate(eq[0], color=BUILD, scale_factor=1.2),
                                             Indicate(eq[2], color=OBJ2, scale_factor=1.2),
                                             lag_ratio=0.55))

        # ---- Onto vs not onto ----
        # 575.74 "a function is called onto"
        self.cue(177.62, 178.62, Indicate(head2[0], color=GOLD_T, scale_factor=1.15))
        # 577.40 "if the entire range is used up in the mapping"
        self.cue(179.28, 180.98, LaggedStart(*[Indicate(e, color=OBJ2, scale_factor=1.5) for e in elB],
                                             lag_ratio=0.3))
        into = Tex(r"Range ", r"$\neq$", r" Image:", r" into, or not onto", font_size=F_BODY, color=INK)
        into[1].set_color(WRONG)
        into[3].set_color(MUTED)
        into.move_to(np.array([3.6, -2.55, 0]))
        # 580.56 "elements of the range which are not used up as images"
        self.cue(182.44, 184.20, Write(into[0:3]))
        # 585.40 "simply called into, or not onto."
        self.cue(187.28, 188.98, Write(into[3]))
        # 589.80 "this is the concept of what we mean by onto."
        self.cue(191.68, 192.92, Indicate(eq, color=GOLD_T, scale_factor=1.1))

        self.head = head2
        self.until(DURATION)
