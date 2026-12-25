"""
Lecture 2, sequences 22-23 - |x-3| < 2, geometrically then algebraically.
Board 4 = bottom-left photo of work/boards/board3-1.png, RIGHT half under "Absolute Value":
  |x-3| < 2 ; hatched number line 1 3 5 ; 1 < x < 5 (underlined) ;
  +sqrt((x-3)^2) < 2 ; (x-3)^2 < 4 ; x^2-6x+5 < 0 ; (x-1)(x-5) < 0 with ">0" / "<0" under the
  factors ; brace "} 1 < x < 5" (underlined) to the right of the last two lines.
Source: work/audio.mp3, [1692.64 s, 1822.52 s], target duration 129.88 s.
Times below are local: t_local = t_abs - 1692.64 (faster-whisper word timestamps, work/timestamps.json).

local  | abs      | spoken cue                                                   | visual action
  0.00 | 1692.64  | "Let me give you an example"                                 | FadeOut the ``distance'' block (left)
  2.96 | 1695.60  | "absolute value of x minus 3"                                | Write |x-3|
  4.66 | 1697.30  | "is less than 2"                                             | Write < 2
 11.32 | 1703.96  | "x is within two units of 3"                                 | Indicate |x-3|<2
 17.30 | 1709.94  | "draw in 3"                                                  | number line, tick and label 3
 18.56 | 1711.20  | "mark off two units on either side"                          | ticks 1, 5, hollow ends, 2-unit arcs
 24.28 | 1716.92  | "x has to be in here"                                        | hatched stretch between 1 and 5
 26.88 | 1717.52  | "In other words"                                             | Write 1 < x < 5 + underline
 33.66 | 1726.30  | "the basic definition"                                       | Indicate the boxed definition
 38.36 | 1731.00  | "positive square root of x minus 3 squared"                  | Write + sqrt((x-3)^2)
 41.46 | 1734.10  | "is less than 2"                                             | Write < 2
 46.62 | 1739.26  | "x minus 3 squared"                                          | Write (x-3)^2
 47.82 | 1740.46  | "is less than 4"                                             | Write < 4
 52.98 | 1745.62  | "x squared minus 6x plus 9 minus 4"                          | Write x^2 -6x +9 -4    [SPOKEN, not on board]
 58.74 | 1751.38  | "Plus 5"                                                     | +9-4 -> +5
 60.18 | 1752.82  | "is less than 0"                                             | Write < 0
 63.96 | 1756.60  | "x minus 1"                                                  | Write (x-1)
 66.34 | 1758.98  | "times x minus 5"                                            | Write (x-5)
 67.90 | 1760.54  | "is less than 0"                                             | Write < 0
 73.02 | 1765.66  | "if the factors have different signs"                        | Indicate both factors
 76.14 | 1768.78  | "x minus 5 is less than x minus 1"                           | Indicate (x-5), then (x-1)
 79.52 | 1772.16  | "this must be the smaller of the two"                        | Write <0 under (x-5)
 81.56 | 1774.20  | "This must be the larger of the two"                         | Write >0 under (x-1)
 85.38 | 1778.02  | "x minus 1 is greater than 0 ... x is greater than 1"        | Indicate (x-1)>0 ; brace + "1 < x"
 90.72 | 1783.36  | "x minus 5 is less than 0 ... x is less than 5"              | Indicate (x-5)<0 ; "< 5"
 96.24 | 1788.88  | "put that all together"                                      | underline 1 < x < 5
102.18 | 1794.82  | "the same answer algebraically ... geometrically"            | gold boxes around both 1 < x < 5
112.84 | 1805.48  | "when you can draw the picture, it's worth 1,000 words"      | green frame + "Picture" around the left block
124.40 | 1817.04  | "resort to the analytic definition"                          | blue frame + "Analytic definition" around the right
128.24 | 1820.88  | "They work hand in hand"                                     | Indicate both frames
129.88 | 1822.52  | (start of segment 17: "Finally ...")                         | end

Off-board (to report): the intermediate x^2-6x+9-4 (spoken), the two arcs "2" marking two units on
either side (spoken: "mark off two units on either side"), the hollow ends at 1 and 5 (strict
inequality), the recap frames with the labels "Picture" / "Analytic definition" (spoken words).
Colours: geometric picture green (OBJ2), analytic frame blue (OBJ1).

Revised after review (2026-12-24); this overrides the table above:
- one block at a time, centred: picture (0-30), algebra (33-83), factored polynomial and
  equivalence (84-112), then |x-3|<2, its interval and 1<x<5 (112-130);
- signs ">0" / "<0" under braces centred on their factors; the equivalence sign replaces the board's brace;
- no underline under 1<x<5 (a light zoom instead); the two recap frames and their labels are gone.
"""

import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "assets"))
from manim import *
from charte import *

T0 = 1692.64       # absolute start of the sequence in audio.mp3
DURATION = 129.88  # 1822.52 - 1692.64


def hollow(position, color=OBJ2):
    """Point exclu : rond creux (meme style que seg10-seg15)."""
    return Circle(radius=0.1, color=color, stroke_width=3,
                  fill_color=BLACK, fill_opacity=1).move_to(position)


class Lecture02Seg16(Scene):
    def until(self, t):
        """Attend jusqu'au temps local t (s), cale sur la table des reperes."""
        dt = t - self.renderer.time
        if dt > 1 / 60:
            self.wait(dt)

    def cue(self, start, end, *anims):
        self.until(start)
        self.play(*anims, run_time=end - start)

    def construct(self):
        # ---- Final state of seg15 ----
        prev = final_state(__file__, 15)
        self.add(*prev.mobjects)
        head = prev.head
        hl = dict(color=BUILD, scale_factor=1.08)

        # 1692.64 "Let me give you an example": clear the board
        self.cue(0.0, 0.6, *[FadeOut(m) for m in others(self, head)])

        # ---- The picture, centred ----
        XLC = 0.0
        ex = formula(r"|x-3|", "<2", size=F_MAIN).move_to(np.array([XLC, 1.6, 0]))
        # 1695.60 "absolute value of x minus 3" / 1697.30 "is less than 2"
        self.cue(2.96, 4.46, Write(ex[0]))
        self.cue(4.66, 5.66, Write(ex[1]))
        # 1703.96 "x is within two units of 3"
        self.cue(11.32, 12.52, Indicate(ex, **hl))

        YN = 0.1
        U = 1.0                                   # one unit on the number line
        X3 = XLC
        pos = lambda v: np.array([X3 + (v - 3) * U, YN, 0])
        nl = Line(pos(-0.1), pos(6.1), color=MUTED, stroke_width=W_AXIS)
        tk = lambda v: Line(pos(v) + DOWN * 0.1, pos(v) + UP * 0.1, color=MUTED, stroke_width=W_AXIS)
        lab = lambda v: formula(str(v), size=F_LABEL).next_to(pos(v), DOWN, buff=0.22)
        t3, t1, t5 = tk(3), tk(1), tk(5)
        l3, l1, l5 = lab(3), lab(1), lab(5)
        l1.align_to(l3, DOWN); l5.align_to(l3, DOWN)
        # 1709.94 "draw in 3"
        self.cue(17.30, 18.50, Create(nl), Create(t3), FadeIn(l3))
        # 1711.20 "mark off two units on either side"
        arcL = ArcBetweenPoints(pos(3) + UP * 0.15, pos(1) + UP * 0.15, angle=PI / 3,
                                color=MUTED, stroke_width=W_BUILD)
        arcR = ArcBetweenPoints(pos(3) + UP * 0.15, pos(5) + UP * 0.15, angle=-PI / 3,
                                color=MUTED, stroke_width=W_BUILD)
        a2L = formula("2", size=F_LABEL, color=MUTED).next_to(arcL, UP, buff=0.08)
        a2R = formula("2", size=F_LABEL, color=MUTED).next_to(arcR, UP, buff=0.08)
        self.cue(18.56, 20.36, Create(arcL), Create(arcR), FadeIn(a2L), FadeIn(a2R),
                 Create(t1), Create(t5), FadeIn(l1), FadeIn(l5))

        # 1716.92 "x has to be in here": hatched stretch (open ends: strict inequality)
        stretch = Line(pos(1), pos(5), color=OBJ2, stroke_width=6)
        hatch = VGroup(*[Line(pos(v) + DOWN * 0.12 + LEFT * 0.08, pos(v) + UP * 0.12 + RIGHT * 0.08,
                              color=OBJ2, stroke_width=3)
                         for v in np.linspace(1.25, 4.75, 13)])
        h1, h5 = hollow(pos(1)), hollow(pos(5))
        self.cue(24.28, 26.18, FadeOut(VGroup(arcL, arcR, a2L, a2R)), Create(stretch),
                 LaggedStart(*[Create(h) for h in hatch], lag_ratio=0.15), FadeIn(h1), FadeIn(h5))

        # 1717.52 "In other words": the answer
        resG = formula("1<x<5", size=F_MAIN).move_to(np.array([XLC, -1.5, 0]))
        self.cue(26.88, 28.38, Write(resG))
        self.cue(28.56, 29.56, Indicate(resG, **hl))
        picture = VGroup(nl, t1, t3, t5, l1, l3, l5, stretch, hatch, h1, h5)
        # the picture leaves before the algebra
        self.cue(30.20, 30.70, FadeOut(VGroup(ex, picture, resG)))

        # ---- The algebra, under the definition, centred ----
        XR = -1.75
        def row(*parts, y):
            m = formula(*parts, size=F_MAIN)
            m.move_to(np.array([0, y, 0])).align_to(np.array([XR, 0, 0]), LEFT)
            return m

        # 1726.30 "go back to the basic definition"
        dfn = formula(r"|x_1-x_2|", "=", "+", r"\sqrt{(x_1-x_2)^2}", size=F_MAIN).move_to(np.array([0, 2.1, 0]))
        dbox = boxed(dfn)
        self.cue(33.66, 34.66, FadeIn(dfn), Create(dbox))

        L1 = row("+", r"\sqrt{(x-3)^2}", "<2", y=0.95)
        # 1731.00 "positive square root of x minus 3 squared" / 1734.10 "is less than 2"
        self.cue(38.36, 41.36, Write(L1[0]), Write(L1[1]))
        self.cue(41.46, 42.56, Write(L1[2]))
        L2 = row("(x-3)^2", "<4", y=0)
        L2.next_to(L1, DOWN, buff=0.28).align_to(np.array([XR, 0, 0]), LEFT)
        # 1735.80 "square both sides"
        self.cue(43.70, 44.70, Indicate(VGroup(L1[1], L1[2]), **hl))
        # 1739.26 "x minus 3 squared" / 1740.46 "is less than 4"
        self.cue(46.62, 47.72, Write(L2[0]))
        self.cue(47.82, 48.92, Write(L2[1]))

        L3a = row("x^2", "-6x", "+9", "-4", y=0)
        L3a.next_to(L2, DOWN, buff=0.28).align_to(np.array([XR, 0, 0]), LEFT)
        L3 = row("x^2", "-6x", "+5", "<0", y=0)
        L3.next_to(L2, DOWN, buff=0.28).align_to(np.array([XR, 0, 0]), LEFT)
        # 1745.62 "x squared minus 6x plus 9 minus 4" (spoken; not on the board)
        self.cue(52.98, 53.98, Write(L3a[0]))
        self.cue(54.18, 55.08, Write(L3a[1]))
        self.cue(55.22, 56.22, Write(L3a[2]))
        self.cue(56.52, 57.42, Write(L3a[3]))
        # 1751.38 "Plus 5" / 1752.82 "is less than 0"
        self.cue(58.74, 59.74, ReplacementTransform(L3a[0:2], L3[0:2]),
                 FadeOut(L3a[2:4]), FadeIn(L3[2]))
        self.cue(60.18, 61.38, Write(L3[3]))

        L4 = row("(x-1)", "(x-5)", "<0", y=0)
        L4.next_to(L3, DOWN, buff=0.28).align_to(np.array([XR, 0, 0]), LEFT)
        # 1756.60 "x minus 1" / 1758.98 "times x minus 5" / 1760.54 "is less than 0"
        self.cue(63.96, 65.16, Write(L4[0]))
        self.cue(66.34, 67.54, Write(L4[1]))
        self.cue(67.90, 68.90, Write(L4[2]))
        # 1765.66 "if the factors have different signs"
        self.cue(73.02, 74.22, Indicate(L4[0], **hl), Indicate(L4[1], **hl))
        # 1768.78 "x minus 5 is less than x minus 1"
        self.cue(76.14, 77.34, Indicate(L4[1], **hl))
        self.cue(78.40, 79.40, Indicate(L4[0], **hl))
        # signs under braces, each centred on its factor
        def sign(factor, text):
            b = Brace(factor, DOWN, buff=0.1, color=INK)
            return VGroup(b, formula(text, size=F_BODY).next_to(b, DOWN, buff=0.1))
        sgP, sgN = sign(L4[0], ">0"), sign(L4[1], "<0")
        # 1772.16 "this must be the smaller of the two" / 1774.20 "the larger of the two"
        self.cue(79.52, 80.72, GrowFromCenter(sgN[0]), Write(sgN[1]))
        self.cue(81.56, 82.76, GrowFromCenter(sgP[0]), Write(sgP[1]))

        # only the factored polynomial stays; the equivalence is written next to it
        fact = VGroup(L4, sgP, sgN)
        iff = formula(r"\Longleftrightarrow", size=F_MAIN)
        resA = formula("1<x", "<5", size=F_MAIN)
        target = VGroup(L4.copy(), iff, resA).arrange(RIGHT, buff=0.35).move_to(np.array([0, 0.6, 0]))
        resA.align_to(target[0], DOWN).shift(UP * (target[0][2][1].get_bottom()[1] - resA[0][0].get_bottom()[1]))
        self.cue(83.60, 84.10, FadeOut(VGroup(dfn, dbox, L1, L2, L3)))
        self.cue(84.10, 84.80, fact.animate.shift(target[0].get_center() - L4.get_center()))
        # 1778.02 "x minus 1 is greater than 0 ... x is greater than 1"
        self.cue(85.38, 86.58, Indicate(VGroup(L4[0], sgP), **hl))
        self.cue(88.66, 89.86, Write(iff), Write(resA[0]))
        # 1783.36 "x minus 5 is less than 0 ... x is less than 5"
        self.cue(90.72, 91.92, Indicate(VGroup(L4[1], sgN), **hl))
        self.cue(94.02, 95.32, Write(resA[1]))
        # 1788.88 "You put that all together"
        self.cue(96.24, 97.24, Indicate(resA, **hl))

        # 1794.82 "the same answer algebraically as we can obtain geometrically" (key result)
        kA = boxed(resA)
        self.cue(102.18, 103.38, Create(kA))

        # ---- Back to the picture: inequality, interval, answer ----
        # 1804.60 "Again, when you can draw the picture, it's worth 1,000 words"
        self.cue(111.96, 112.46, FadeOut(VGroup(fact, iff, resA, kA)))
        self.cue(112.84, 113.84, Write(ex))
        self.cue(114.00, 115.20, Create(nl), *[FadeIn(m) for m in (t1, t3, t5, l1, l3, l5)])
        self.cue(115.20, 116.40, Create(stretch), FadeIn(hatch), FadeIn(h1), FadeIn(h5))
        self.cue(116.60, 117.80, Write(resG))
        # 1817.04 "resort to the analytic definition"
        self.cue(124.40, 125.60, Indicate(ex, color=OBJ1, scale_factor=1.1))
        # 1820.88 "They work hand in hand"
        self.cue(128.24, 129.24, Indicate(ex, color=OBJ1, scale_factor=1.06),
                 Indicate(resG, color=OBJ2, scale_factor=1.06))

        self.head = head
        self.until(DURATION)
