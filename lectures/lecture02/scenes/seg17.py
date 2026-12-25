"""
Lecture 2, sequence 24 - Arithmetic of functions: what f = g means, and a counter-example.
Board 5 = top-right photo of work/boards/board3-1.png, LEFT half:
  "Arithmetic of (Real) Functions" ; "f=g means" (f=g underlined) ; "1. dom f = dom g (=A)" ;
  "2. f(x)=g(x), all x in A" ; "Example: A={0,1}, B={0,1}" ; one diagram A -> B labelled f
  (0->0, 1->1) with A and B written under the circles ; tables "f: 0->0, 1->1" and "g: 0->1, 1->0".
Source: work/audio.mp3, [1822.52 s, 1915.90 s], target duration 93.38 s.
Times below are local: t_local = t_abs - 1822.52 (faster-whisper word timestamps, work/timestamps.json).

local | abs      | spoken cue                                                  | visual action
 0.00 | 1822.52  | "Finally"                                                   | FadeOut all seg16 content (title stays)
 3.08 | 1825.60  | "the arithmetic of functions"                               | title -> "Arithmetic of (real) functions"
16.32 | 1838.84  | "for two functions to be equal"                             | Write "f=g means" (f=g underlined)
23.20 | 1845.72  | "they're defined on the same domain"                        | Write "1. dom f = dom g (=A)"
27.36 | 1849.88  | "for each input in a domain, each function ... same output" | Write "2. f(x)=g(x), all x in A"
31.44 | 1853.96  | "the same output"                                           | gold box around the definition
32.99 | 1855.51  | "For example"                                               | Write "Example:"
34.60 | 1857.12  | "suppose A is a set ... 0 and 1"                            | Write A={0,1} ; circle A with 0, 1
38.22 | 1860.74  | "suppose B is also the set ... 0 and 1"                     | Write B={0,1} ; circle B with 0, 1
46.80 | 1869.32  | "One such function would be f"                              | label f
47.44 | 1869.96  | "It maps 0 into 0"                                          | blue arrow 0 -> 0
49.02 | 1871.54  | "It maps 1 into 1"                                          | blue arrow 1 -> 1
52.66 | 1875.18  | "Another function, which I'll call g"                       | Write table header g
56.84 | 1879.36  | "f does what? It maps 0 into 0 and 1 into 1"                | table f: header, 0->0, 1->1
61.52 | 1884.04  | "What does g do?"                                           | second diagram A, B (for g)   [ILLUSTRATION]
63.98 | 1886.50  | "g maps 0 into 1 and 1 into 0"                              | table rows 0->1, 1->0 + green arrows
70.88 | 1893.40  | "They both have the same domain"                            | Indicate both A ; check mark after line 1
73.76 | 1896.28  | "They both have the same image"                             | Indicate both B (spoken only)
77.06 | 1899.58  | "element for element, they're not the same"                 | red cross after line 2
78.64 | 1901.16  | "f and g do different things to 0"                          | Indicate both arrows leaving 0
81.38 | 1903.90  | "f sends 0 into 0, g sends 0 into 1"                        | Write f(0)=0, g(0)=1        [SPOKEN]
88.96 | 1911.48  | "they're not equal"                                         | Write => f != g             [SPOKEN]
90.14 | 1912.66  | "So equality means I can't tell f and g [apart]"            | Indicate the boxed definition
93.38 | 1915.90  | (start of segment 18: "Now the next kind of question")      | end

Off-board (to report): the whole second diagram carrying g's arrows (green), the check / cross marks
after conditions 1 and 2, the lines "f(0)=0, g(0)=1" and "=> f != g" (spoken), the highlights of
the A and B circles at "same domain" / "same image" (spoken only). The board's small underlines
under the domain element 1 in both tables are not reproduced.
Final state for seg18: title "Arithmetic of (real) functions"; left column: boxed definition with
check / cross, then f(0)=0, g(0)=1 and => f != g; right column: "Example: A={0,1}, B={0,1}",
diagram f (top) with table f, diagram g (bottom) with table g.
"""

import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "assets"))
from manim import *
from charte import *

T0 = 1822.52       # absolute start of the sequence in audio.mp3
DURATION = 93.38   # 1915.90 - 1822.52


def fn_arrow(start, end, color=OBJ1, angle=-0.35):
    """Fleche courbe (bombee vers le haut) d'un element de A vers un element de B."""
    return CurvedArrow(start, end, angle=angle, color=color, stroke_width=3, tip_length=0.18)


class Lecture02Seg17(Scene):
    def until(self, t):
        """Attend jusqu'au temps local t (s), cale sur la table des reperes."""
        dt = t - self.renderer.time
        if dt > 1 / 60:
            self.wait(dt)

    def cue(self, start, end, *anims):
        self.until(start)
        self.play(*anims, run_time=end - start)

    def construct(self):
        prev = final_state(__file__, 16)
        self.add(*prev.mobjects)
        head = prev.head

        hl = dict(color=BUILD, scale_factor=1.08)

        # 1822.52 "Finally"
        self.cue(0.0, 0.5, *[FadeOut(m) for m in others(self, head)])
        # 1825.60 "the arithmetic of functions"
        head2 = title("Arithmetic of (real) functions")
        self.cue(3.08, 4.08, FadeTransform(head, head2))

        # ---- Left column: the definition of f = g (board 5, left half, top) ----
        XL = -6.25
        d0 = Tex(r"$\underline{f=g}$", r" means", font_size=F_MAIN, color=INK)
        d1 = Tex(r"1. ", r"dom $f$ = dom $g$", r" $(=A)$", font_size=F_MAIN, color=INK)
        d2 = Tex(r"2. ", r"$f(x)=g(x)$", r", all $x\in A$", font_size=F_MAIN, color=INK)
        d0.move_to(np.array([0, 1.75, 0])).align_to(np.array([XL, 0, 0]), LEFT)
        d1.move_to(np.array([0, 1.0, 0])).align_to(np.array([XL + 0.4, 0, 0]), LEFT)
        d2.move_to(np.array([0, 0.3, 0])).align_to(np.array([XL + 0.4, 0, 0]), LEFT)
        dbox = boxed(VGroup(d0, d1, d2))

        # 1838.84 "for two functions to be equal"
        self.cue(16.32, 17.52, Write(d0))
        # 1845.72 "they're defined on the same domain"
        self.cue(23.20, 24.90, Write(d1))
        # 1849.88 "for each input in a domain, each function gives you the same output"
        self.cue(27.36, 29.36, Write(d2))
        # 1853.96 "the same output" (key result)
        self.cue(31.44, 32.44, Create(dbox))

        # ---- Right column: the example ----
        exl = Tex(r"Example: ", r"$A=\{0,1\}$", r", ", r"$B=\{0,1\}$", font_size=F_BODY, color=INK)
        exl.move_to(np.array([0, 2.1, 0])).align_to(np.array([0.3, 0, 0]), LEFT)

        r = 0.6
        def diagram(y):
            cA, cB = np.array([0.95, y, 0]), np.array([2.85, y, 0])
            circA = Circle(radius=r, color=INK, stroke_width=W_CURVE - 1).move_to(cA)
            circB = Circle(radius=r, color=INK, stroke_width=W_CURVE - 1).move_to(cB)
            ea = VGroup(formula("0").move_to(cA + UP * 0.24), formula("1").move_to(cA + DOWN * 0.24))
            eb = VGroup(formula("0").move_to(cB + UP * 0.24), formula("1").move_to(cB + DOWN * 0.24))
            lA = formula("A").next_to(circA, DOWN, buff=0.12)
            lB = formula("B").next_to(circB, DOWN, buff=0.12)
            return cA, cB, circA, circB, ea, eb, lA, lB

        yF, yG = 0.8, -1.45
        cAf, cBf, circAf, circBf, eaf, ebf, lAf, lBf = diagram(yF)
        cAg, cBg, circAg, circBg, eag, ebg, lAg, lBg = diagram(yG)

        def arr(ea, eb, i, j, color, angle):
            return fn_arrow(ea[i].get_right() + RIGHT * 0.1, eb[j].get_left() + LEFT * 0.1,
                            color=color, angle=angle)

        f00 = arr(eaf, ebf, 0, 0, OBJ1, -0.35)
        f11 = arr(eaf, ebf, 1, 1, OBJ1, -0.35)
        g01 = arr(eag, ebg, 0, 1, OBJ2, -0.15)
        g10 = arr(eag, ebg, 1, 0, OBJ2, -0.15)
        labf = formula("f", color=OBJ1).move_to(np.array([1.9, yF + 0.72, 0]))
        labg = formula("g", color=OBJ2).move_to(np.array([1.9, yG + 0.72, 0]))

        # 1855.51 "For example"
        self.cue(32.99, 33.99, Write(exl[0]))
        # 1857.12 "suppose A is a set whose elements consist of 0 and 1"
        self.cue(34.60, 35.80, Write(exl[1]))
        self.cue(36.72, 37.72, Create(circAf), FadeIn(eaf), FadeIn(lAf))
        # 1860.74 "And suppose B is also the set whose elements consist of 0 and 1"
        self.cue(38.22, 39.42, Write(exl[2]), Write(exl[3]))
        self.cue(41.02, 42.02, Create(circBf), FadeIn(ebf), FadeIn(lBf))
        # 1869.32 "One such function would be f"
        self.cue(46.80, 47.40, Write(labf))
        # 1869.96 "It maps 0 into 0" / 1871.54 "It maps 1 into 1"
        self.cue(47.44, 48.44, Create(f00))
        self.cue(49.02, 50.02, Create(f11))

        # ---- Tables (board: f and g columns under the diagram) ----
        XT = 5.0
        def table(name, color, rows, y):
            hd = formula(name, color=color)
            r0 = formula(*rows[0])
            r1 = formula(*rows[1])
            g = VGroup(hd, r0, r1).arrange(DOWN, buff=0.18)
            g.move_to(np.array([XT, y, 0]))
            return hd, r0, r1
        tfh, tf0, tf1 = table("f", OBJ1, [("0", r"\to", "0"), ("1", r"\to", "1")], yF - 0.05)
        tgh, tg0, tg1 = table("g", OBJ2, [("0", r"\to", "1"), ("1", r"\to", "0")], yG - 0.05)

        # 1875.18 "Another function, which I'll call g"
        self.cue(52.66, 53.26, Write(tgh))
        # 1879.36 "see, f does what?" / "It maps 0 into 0 and 1 into 1"
        self.cue(56.84, 57.44, Write(tfh))
        self.cue(58.00, 59.20, Write(tf0), Indicate(f00, color=OBJ1, scale_factor=1.05))
        self.cue(60.50, 61.50, Write(tf1), Indicate(f11, color=OBJ1, scale_factor=1.05))
        # 1884.04 "What does g do?" (second diagram: illustration, not on the board)
        self.cue(61.52, 62.92, Create(circAg), Create(circBg), FadeIn(eag), FadeIn(ebg),
                 FadeIn(lAg), FadeIn(lBg), FadeIn(labg))
        # 1886.50 "g maps 0 into 1" / 1888.78 "and 1 into 0"
        self.cue(63.98, 65.38, Write(tg0), Create(g01))
        self.cue(65.96, 66.96, Write(tg1), Create(g10))

        # ---- Comparison ----
        ok = MathTex(r"\checkmark", font_size=F_MAIN, color=OBJ2)
        ok.next_to(dbox, RIGHT, buff=0.15).match_y(d1)
        no = MathTex(r"\times", font_size=F_MAIN, color=WRONG)
        no.next_to(dbox, RIGHT, buff=0.15).match_y(d2)
        # 1893.40 "They both have the same domain"
        self.cue(70.88, 71.88, Indicate(VGroup(circAf, eaf, circAg, eag), **hl),
                 Indicate(d1[1], **hl))
        self.cue(71.88, 72.38, FadeIn(ok))
        # 1896.28 "They both have the same image" (spoken only)
        self.cue(73.76, 74.76, Indicate(VGroup(circBf, ebf, circBg, ebg), **hl))
        # 1899.58 "element for element, they're not the same"
        self.cue(77.06, 77.56, FadeIn(no))
        self.cue(77.56, 78.56, Indicate(d2[1], color=WRONG, scale_factor=1.08))
        # 1901.16 "f and g do different things to 0"
        self.cue(79.70, 80.70, Indicate(VGroup(eaf[0], eag[0]), **hl),
                 Indicate(f00, **hl), Indicate(g01, **hl))
        # 1903.90 "f sends 0 into 0" / 1905.74 "g sends 0 into 1"  (spoken)
        c1 = formula(r"f(0)=0", r",\quad", r"g(0)=1", size=F_MAIN)
        c1[0].set_color(OBJ1); c1[2].set_color(OBJ2)
        c1.move_to(np.array([-3.2, -1.0, 0]))
        self.cue(81.38, 82.58, Write(c1[0]), Indicate(tf0, **hl))
        self.cue(83.22, 84.52, Write(c1[1]), Write(c1[2]), Indicate(tg0, **hl))
        # 1911.48 "they're not equal"  (spoken)
        c2 = formula(r"\Rightarrow", r"f\neq g", size=F_MAIN).move_to(np.array([-3.2, -1.85, 0]))
        c2[1].set_color(WRONG)
        self.cue(88.96, 89.96, Write(c2))
        # 1912.66 "So equality means I can't tell f and g [apart]"
        self.cue(90.14, 91.34, Indicate(VGroup(dbox, d0, d1, d2), color=GOLD_T, scale_factor=1.04))

        self.head = head2
        self.until(DURATION)
