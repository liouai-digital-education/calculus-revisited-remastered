"""
Lecture 2, sequence 25 - Sums and products of functions.
Board 5 = top-right photo of work/boards/board3-1.png, RIGHT half:
  "Sums, Products, etc of functions" ; "A={1,2,3}" ; "f(x)=2x, x in A" ; "g(x)=x+1, x in A" ;
  "h(x)=f(x)+g(x) = 2x+(x+1) = 3x+1" ; "K(x)=f(x)g(x) = 2x^2+2x" ;
  diagram: A (left circle, 1 2 3) --h--> B (right circle, 4 7 10), labels A, h, B above.
Source: work/audio.mp3, [1915.90 s, 2037.94 s], target duration 122.04 s.
Times below are local: t_local = t_abs - 1915.90 (faster-whisper word timestamps, work/timestamps.json).

local  | abs      | spoken cue                                              | visual action
  0.00 | 1915.90  | "Now the next kind of question"                         | FadeOut all seg17 content (title stays)
  4.28 | 1920.18  | "Can I add two functions?"                              | title -> "Sums, products, etc. of functions"
 19.10 | 1935.00  | "define f of x to be 2x for all x in A"                 | Write f(x)=2x, then ", x in A"
 23.26 | 1939.16  | "if A is 1, 2, 3"                                       | Write A={1,2,3}
 24.66 | 1940.56  | "f of 1 will be 2, f of 2 ... 4, f of 3 ... 6"          | muted f(1)=2, f(2)=4, f(3)=6   [SPOKEN]
 32.84 | 1948.74  | "g of x will be x plus 1 for each x in A"               | Write g(x)=x+1, then ", x in A"
 36.88 | 1952.78  | "g of 1 will be 2, g of 2 ... 3, g of 3 ... 4"          | muted g(1)=2, g(2)=3, g(3)=4   [SPOKEN]
 44.52 | 1960.42  | "can I add f of x and g of x?"                          | Write f(x)+g(x)
 47.22 | 1963.12  | "f of x is 2x, g of x is x plus 1"                      | Indicate f line, then g line
 50.72 | 1966.62  | "So if I add these"                                     | Write = 2x+(x+1)
 51.86 | 1967.76  | "I get h of x"                                          | Write h(x) =
 52.50 | 1968.40  | "is 3x plus 1"                                          | Write = 3x+1 ; gold box
 56.34 | 1972.24  | "could I have multiplied these two?"                    | Write f(x)g(x)
 59.14 | 1975.04  | "f of x is 2x, g of x is x plus 1"                      | Indicate f line, then g line
 62.56 | 1978.46  | "If I multiply these together"                          | Write K(x) =   (K on board, not spoken)
 64.80 | 1980.70  | "2x times x plus 1"                                     | Indicate f(x)g(x)
 67.58 | 1983.48  | "the same as 2x squared plus 2x"                        | Write = 2x^2+2x ; gold box
 76.36 | 1992.26  | "Here's A"                                              | circle A with 1, 2, 3, label A
 80.72 | 1996.62  | "if you add f and g, what do you get?"                  | circle B, label h
 82.96 | 1998.86  | "If A [x] is 1"                                         | Indicate 1
 84.80 | 2000.70  | "3x plus 1 is 4"                                        | arrow 1 -> 4 ; h(1)=3.1+1=4
 89.58 | 2005.48  | "2 times 3 plus 1 is 7" (slip: 3 times 2)               | arrow 2 -> 7 ; h(2)=3.2+1=7  (written correctly)
 92.82 | 2008.72  | "3 times 3 plus 1 is 10"                                | arrow 3 -> 10 ; h(3)=3.3+1=10
 97.62 | 2013.52  | "our image, if I want to call it B"                     | Indicate circle B ; Write B
100.58 | 2016.48  | "This would be the sum of the two functions f and g"    | Indicate h box
105.54 | 2021.44  | "for the product, I could do the same kind of thing"    | Indicate K box
108.18 | 2024.08  | "In other words"                                        | FadeOut computations
110.60 | 2026.50  | "since both the output of f and the g machines are real"| Write "Outputs f(x), g(x) are real numbers"  [SPOKEN]
115.68 | 2031.58  | "the sum of two real numbers is a real number"          | Write f(x)+g(x) in R                         [SPOKEN]
118.48 | 2034.38  | "and multiply"                                          | Write , f(x)g(x) in R                       [SPOKEN]
119.92 | 2035.82  | "to form functions"                                     | Indicate both boxes
122.04 | 2037.94  | (start of segment 19: "But there's one other ...")      | end

Off-board (to report): the muted value lines f(1)=2... and g(1)=2... (spoken only); the
computations h(1)=3.1+1=4, h(2)=3.2+1=7, h(3)=3.3+1=10 (spoken; the slip "2 times 3" is written
correctly as 3.2); the two justification lines (spoken). Subtraction is spoken only (title "etc.").
Final state for seg19: title "Sums, products, etc. of functions"; left column A={1,2,3}, f and g
definitions with their values, diagram A --h--> B (1->4, 2->7, 3->10); right column boxed h
derivation, boxed K derivation, then the two justification lines.

Revised after review (2026-12-24); this overrides the table above:
- the product is written k(x), lower case (the board has K);
- h is white like f and g (formula, values, label and arrows).
"""

import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "assets"))
from manim import *
from charte import *

T0 = 1915.90       # absolute start of the sequence in audio.mp3
DURATION = 122.04  # 2037.94 - 1915.90


def fn_arrow(start, end, color=OBJ1, angle=-0.35):
    """Fleche courbe (bombee vers le haut) d'un element de A vers un element de B (seg17)."""
    return CurvedArrow(start, end, angle=angle, color=color, stroke_width=3, tip_length=0.18)


class Lecture02Seg18(Scene):
    def until(self, t):
        """Attend jusqu'au temps local t (s), cale sur la table des reperes."""
        dt = t - self.renderer.time
        if dt > 1 / 60:
            self.wait(dt)

    def cue(self, start, end, *anims):
        self.until(start)
        self.play(*anims, run_time=end - start)

    def construct(self):
        prev = final_state(__file__, 17)
        self.add(*prev.mobjects)
        head = prev.head

        hl = dict(color=BUILD, scale_factor=1.08)

        # 1915.90 "Now the next kind of question"
        self.cue(0.0, 0.5, *[FadeOut(m) for m in others(self, head)])
        # 1920.18 "Can I add two functions?"
        head2 = title(r"Sums, products, etc.\ of functions")
        self.cue(4.28, 5.28, FadeTransform(head, head2))

        # ---- Left column: the two functions on A (board 5, right half) ----
        XL = -5.1
        def left(m, y, dx=0.0):
            return m.move_to(np.array([0, y, 0])).align_to(np.array([XL + dx, 0, 0]), LEFT)
        lA = left(formula(r"A=\{1,2,3\}"), 2.05)
        lf = left(formula("f(x)", "=", "2x", r",\ x\in A"), 1.4)
        vf = left(formula("f(1)=2", r",\ ", "f(2)=4", r",\ ", "f(3)=6", color=MUTED, size=F_LABEL),
                  0.92, 0.4)
        lg = left(formula("g(x)", "=", "x+1", r",\ x\in A"), 0.32)
        vg = left(formula("g(1)=2", r",\ ", "g(2)=3", r",\ ", "g(3)=4", color=MUTED, size=F_LABEL),
                  -0.16, 0.4)

        # 1935.00 "Suppose we define f of x to be 2x for all x in A"
        self.cue(19.10, 20.80, Write(VGroup(*lf[0:3])))
        self.cue(20.82, 21.72, Write(lf[3]))
        # 1939.16 "if A is 1, 2, 3"
        self.cue(23.26, 24.26, Write(lA))
        # 1940.56 "f of 1 will be 2" / 1941.96 "f of 2 will be 4" / 1943.40 "f of 3 will be 6"
        self.cue(24.66, 25.46, FadeIn(vf[0]))
        self.cue(26.06, 26.86, FadeIn(vf[1]), FadeIn(vf[2]))
        self.cue(27.50, 28.30, FadeIn(vf[3]), FadeIn(vf[4]))
        # 1948.74 "g of x will be x plus 1 for each x in A"
        self.cue(32.84, 34.40, Write(VGroup(*lg[0:3])))
        self.cue(34.50, 35.46, Write(lg[3]))
        # 1952.78 "g of 1 will be 2" / 1954.34 "g of 2 will be 3" / 1956.30 "g of 3 will be 4"
        self.cue(36.88, 37.68, FadeIn(vg[0]))
        self.cue(38.44, 39.24, FadeIn(vg[1]), FadeIn(vg[2]))
        self.cue(40.40, 41.20, FadeIn(vg[3]), FadeIn(vg[4]))

        # ---- Right column: sum h and product k ----
        h1 = formula("h(x)", "=", "f(x)", "+", "g(x)")
        h2 = formula("=", "2x", "+", "(x+1)")
        h3 = formula("=", "3x+1")
        k1 = formula("k(x)", "=", "f(x)", "g(x)")
        k2 = formula("=", "2x^2+2x")
        XR = 1.6
        h1.move_to(np.array([0, 1.95, 0])).align_to(np.array([XR, 0, 0]), LEFT)
        for m, y in ((h2, 1.38), (h3, 0.81)):
            m.move_to(np.array([0, y, 0]))
            m.shift(RIGHT * (h1[1].get_left()[0] - m[0].get_left()[0]))
        k1.move_to(np.array([0, -0.32, 0])).align_to(np.array([XR, 0, 0]), LEFT)
        k2.move_to(np.array([0, -0.92, 0]))
        k2.shift(RIGHT * (k1[1].get_left()[0] - k2[0].get_left()[0]))
        hbox = boxed(VGroup(h1, h2, h3))
        kbox = boxed(VGroup(k1, k2))

        # 1960.42 "can I add f of x and g of x?"
        self.cue(44.52, 45.92, Write(VGroup(*h1[2:])))
        # 1963.12 "f of x is 2x" / 1964.58 "g of x is x plus 1"
        self.cue(47.22, 48.22, Indicate(lf, **hl))
        self.cue(48.68, 49.68, Indicate(lg, **hl))
        # 1966.62 "So if I add these" / 1967.76 "I get h of x" / 1968.40 "is 3x plus 1"
        self.cue(50.72, 51.72, Write(h2))
        self.cue(51.86, 52.46, Write(VGroup(*h1[0:2])))
        self.cue(52.50, 53.72, Write(h3))
        self.cue(53.80, 54.80, Create(hbox))

        # 1972.24 "could I have multiplied these two?"
        self.cue(56.34, 57.34, Write(VGroup(*k1[2:])))
        # 1975.04 "f of x is 2x" / 1976.46 "g of x is x plus 1"
        self.cue(59.14, 60.14, Indicate(lf, **hl))
        self.cue(60.56, 61.56, Indicate(lg, **hl))
        # 1978.46 "If I multiply these together" (k: board only, written K there)
        self.cue(62.56, 63.46, Write(VGroup(*k1[0:2])))
        # 1980.70 "2x times x plus 1"
        self.cue(64.80, 66.10, Indicate(VGroup(*k1[2:]), **hl))
        # 1983.48 "which is the same as 2x squared plus 2x"
        self.cue(67.58, 68.98, Write(k2))
        self.cue(69.10, 70.10, Create(kbox))

        # ---- Picture of the sum: A --h--> B (board 5, right) ----
        R = 0.72
        cA, cB = np.array([-4.0, -1.78, 0]), np.array([-1.45, -1.78, 0])
        circA = Circle(radius=R, color=INK, stroke_width=W_CURVE - 1).move_to(cA)
        circB = Circle(radius=R, color=INK, stroke_width=W_CURVE - 1).move_to(cB)
        dy = 0.42
        ea = VGroup(*[formula(s).move_to(cA + UP * dy * (1 - i)) for i, s in enumerate("123")])
        eb = VGroup(*[formula(s).move_to(cB + UP * dy * (1 - i)) for i, s in enumerate(["4", "7", "10"])])
        labA = formula("A").next_to(circA, UP, buff=0.12)
        labB = formula("B").next_to(circB, UP, buff=0.12)
        labh = formula("h").move_to(np.array([(cA[0] + cB[0]) / 2, labA.get_y() + 0.05, 0]))
        arrows = [fn_arrow(ea[i].get_right() + RIGHT * 0.12, eb[i].get_left() + LEFT * 0.12,
                           color=INK, angle=-0.15) for i in range(3)]

        comps = VGroup(
            formula("h(1)", r"=3\cdot 1+1", "=4"),
            formula("h(2)", r"=3\cdot 2+1", "=7"),
            formula("h(3)", r"=3\cdot 3+1", "=10"),
        )
        comps.arrange(DOWN, buff=0.18, aligned_edge=LEFT)
        comps.move_to(np.array([0, -2.2, 0])).align_to(np.array([XR, 0, 0]), LEFT)

        # 1992.26 "Here's A"
        self.cue(76.36, 77.56, Create(circA), FadeIn(ea), FadeIn(labA))
        # 1996.62 "if you add f and g, what do you get?"
        self.cue(80.72, 81.92, Create(circB), Write(labh))
        # 1998.86 "If A [x] is 1"
        self.cue(82.96, 83.76, Indicate(ea[0], **hl))
        # 2000.70 "3x plus 1 is 4"
        self.cue(84.80, 86.80, Create(arrows[0]), FadeIn(eb[0]), Write(comps[0]))
        # 2005.48 "2 times 3 plus 1 is 7"  (slip: x = 2 gives 3.2+1, written correctly)
        self.cue(89.58, 91.38, Create(arrows[1]), FadeIn(eb[1]), Write(comps[1]))
        # 2008.72 "3 times 3 plus 1 is 10"
        self.cue(92.82, 94.66, Create(arrows[2]), FadeIn(eb[2]), Write(comps[2]))
        # 2013.52 "our image, if I want to call it B"
        self.cue(97.62, 98.62, Indicate(VGroup(circB, eb), **hl))
        self.cue(98.84, 99.44, Write(labB))
        # 2016.48 "This would be the sum of the two functions f and g"
        self.cue(100.58, 101.78, Indicate(VGroup(hbox, h1, h2, h3), color=GOLD_T, scale_factor=1.04),
                 Indicate(VGroup(labh, *arrows), color=GOLD_T, scale_factor=1.04))
        # 2021.44 "similarly, for the product"
        self.cue(105.54, 106.74, Indicate(VGroup(kbox, k1, k2), color=GOLD_T, scale_factor=1.04))
        # 2024.08 "In other words"
        self.cue(108.18, 108.68, FadeOut(comps))

        # ---- Why it works (spoken) ----
        j1 = Tex(r"Outputs $f(x)$, $g(x)$ are real numbers", font_size=F_BODY, color=INK)
        j2 = formula("f(x)+g(x)", r"\in\mathbb{R}", r",\quad", "f(x)g(x)", r"\in\mathbb{R}")
        j1.move_to(np.array([0, -1.82, 0])).align_to(np.array([XR - 0.2, 0, 0]), LEFT)
        j2.move_to(np.array([0, -2.45, 0])).align_to(np.array([XR - 0.2, 0, 0]), LEFT)
        # 2026.50 "since both the output of f and the g machines are real numbers"
        self.cue(110.60, 112.10, Write(j1))
        # 2031.58 "the sum of two real numbers is a real number"
        self.cue(115.68, 116.88, Write(VGroup(*j2[0:2])))
        # 2034.38 "I can add and multiply"
        self.cue(118.48, 119.48, Write(VGroup(*j2[2:])))
        # 2035.82 "functions to form functions"
        self.cue(119.92, 121.12, Indicate(VGroup(hbox, h1, h2, h3), color=GOLD_T, scale_factor=1.04),
                 Indicate(VGroup(kbox, k1, k2), color=GOLD_T, scale_factor=1.04))

        self.head = head2
        self.keep = SimpleNamespace(lf=lf, lg=lg)
        self.until(DURATION)
