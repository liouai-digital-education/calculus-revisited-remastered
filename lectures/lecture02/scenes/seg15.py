"""
Lecture 2, sequences 20-21 - Distance between numbers, then absolute value.
Board 4 = bottom-left photo of work/boards/board3-1.png:
  LEFT half, bottom: ``distance''(x1,x2) = { x2-x1 ; x1-x2 } and a number line with x1 < x2,
                     an arrow x1 -> x2 above the line and an arrow x2 -> x1 below it.
  RIGHT half, top:   "Absolute Value", |x1-x2| = +sqrt((x1-x2)^2).
Source: work/audio.mp3, [1575.28 s, 1692.64 s], target duration 117.36 s.
Times below are local: t_local = t_abs - 1575.28 (faster-whisper word timestamps, work/timestamps.json).

local  | abs      | spoken cue                                                   | visual action
  0.00 | 1575.28  | "And you see what we do when the neighborhood is deleted"    | (seg14 final state held)
  4.18 | 1579.46  | "How close you are to that point"                            | Indicate the interval around the hollow 3
  6.54 | 1581.82  | "And by the way, this brings us to another ... aspect"       | FadeOut the whole deleted-neighborhood board
 14.62 | 1589.90  | "Do you really talk about the distance between numbers?"     | title -> "Distance between numbers"
 18.78 | 1594.06  | "is 7 near 3?"                                               | Write "Is 7 near 3?"               [SPOKEN, not on board]
 29.34 | 1604.62  | "you certainly don't mean close to in the geometric sense"   | Write grey aside                   [SPOKEN, not on board]
 32.64 | 1607.92  | "You mean the difference between them is small"              | Write "The difference ... is small" [SPOKEN, not on board]
 39.74 | 1615.02  | "being close to a point" ... "algebraically?"                | Indicate "difference ... small"
 44.98 | 1620.26  | "You see, geometrically"                                     | FadeOut the three spoken lines
 45.38 | 1620.66  | "how do you talk about the distance between x1 and x2"       | number line + ``distance''(x1,x2) =
 48.20 | 1623.48  | "x1"                                                         | point x1
 48.80 | 1624.08  | "x2"                                                         | point x2
 49.72 | 1625.00  | "if you're going this way"                                   | arrow x1 -> x2 (above the line)
 53.30 | 1628.58  | "x2 minus x1"                                                | brace + x2 - x1
 55.56 | 1630.84  | "If you're going the other way"                              | arrow x2 -> x1 (below the line)
 59.70 | 1634.98  | "it's x1 minus x2"                                           | x1 - x2
 66.16 | 1641.44  | "just the magnitude of the difference"                       | Indicate both cases
 74.92 | 1650.20  | "the concept of absolute value"                              | title -> "Absolute value"
 77.28 | 1652.56  | "most critical analytical geometric topics"                  | Indicate title
 86.86 | 1662.14  | "vertical bars here, x1 minus x2"                            | Write |x1 - x2|
 91.54 | 1666.82  | "to be"                                                      | Write "="
 92.12 | 1667.40  | "the positive"                                               | Write "+"
 92.54 | 1667.82  | "square root"                                                | radical sign
 93.84 | 1669.12  | "of x1 minus x2"                                             | (x1 - x2)
 95.02 | 1670.30  | "squared"                                                    | exponent 2
 95.84 | 1671.12  | "And in plain English"                                       | gold box (key result)
 98.70 | 1673.98  | "when you square and then take the positive square root"     | Indicate +sqrt(...)
105.74 | 1681.02  | "If it's positive here, you haven't changed anything"        | Write note 1                       [SPOKEN, not on board]
108.78 | 1684.06  | "if x1 minus x2 were negative"                               | Write "If x1 - x2 < 0:"            [SPOKEN, not on board]
114.88 | 1690.16  | "change the sign"                                            | Write "the sign is changed"        [SPOKEN, not on board]
116.70 | 1691.98  | (end of sentence)                                            | FadeOut both notes
117.36 | 1692.64  | (start of segment 16: "Let me give you an example")          | end

Off-board (to report): the three lines on 7 and 3 and nearness (spoken), the grey aside, the two
plain-English notes (spoken). Colours: arrow x1->x2 and x2-x1 blue, arrow x2->x1 and x1-x2 green.

Revised after review (2026-12-24); this overrides the table above:
- everything is centred; the "distance" block is erased at 74.3, when absolute value begins;
- ``distance''(x1,x2) = is centred on its brace.
"""

import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "assets"))
from manim import *
from charte import *

T0 = 1575.28       # absolute start of the sequence in audio.mp3
DURATION = 117.36  # 1692.64 - 1575.28


class Lecture02Seg15(Scene):
    def until(self, t):
        """Attend jusqu'au temps local t (s), cale sur la table des reperes."""
        dt = t - self.renderer.time
        if dt > 1 / 60:
            self.wait(dt)

    def cue(self, start, end, *anims):
        self.until(start)
        self.play(*anims, run_time=end - start)

    def construct(self):
        # ---- Final state of seg14 ----
        prev = final_state(__file__, 14)
        self.add(*prev.mobjects)
        head, stretch = prev.head, prev.keep.stretch

        hl = dict(color=BUILD, scale_factor=1.08)

        # 1579.46 "How close you are to that point"
        self.cue(4.18, 5.38, Indicate(stretch, color=OBJ2, scale_factor=1.04))
        # 1581.82 "this brings us to another very fascinating aspect": clear the board
        self.cue(6.54, 7.54, *[FadeOut(m) for m in others(self, head)])

        # 1589.90 "Do you really talk about the distance between numbers?"
        head2 = Tex("Distance between numbers", font_size=F_TITLE, color=GOLD_T).to_edge(UP, buff=0.4)
        self.cue(14.62, 15.62, ReplacementTransform(head, head2))

        # Spoken lines (not on the board), centred, removed before the board work starts
        n1 = Tex("Is $7$ near $3$?", font_size=F_MAIN, color=INK)
        n2 = Tex("Not ``close'' in the geometric sense", font_size=F_BODY, color=MUTED)
        n3 = Tex("The difference between them is small", font_size=F_MAIN, color=INK)
        notes = VGroup(n1, n2, n3).arrange(DOWN, buff=0.45).move_to(np.array([0, 0.6, 0]))
        # 1594.06 "is 7 near 3?"
        self.cue(18.78, 19.98, Write(n1))
        # 1604.62 "you certainly don't mean close to in the geometric sense"
        self.cue(29.34, 30.84, Write(n2))
        # 1607.92 "You mean the difference between them is small"
        self.cue(32.64, 34.14, Write(n3))
        # 1614.96 "being close to a point ... how do we talk about that algebraically?"
        self.cue(39.74, 40.94, Indicate(n3, **hl))
        # 1620.26 "You see, geometrically"
        self.cue(44.98, 45.38, FadeOut(notes))

        # ---- The "distance" block (board 4, left half, bottom), centred ----
        lhs = Tex(r"``distance''$(x_1,x_2)=$", font_size=F_MAIN, color=INK)
        c1 = formula("x_2-x_1", size=F_MAIN, color=OBJ1)
        c2 = formula("x_1-x_2", size=F_MAIN, color=OBJ2).next_to(c1, DOWN, buff=0.4)
        brace = Brace(VGroup(c1, c2), LEFT, buff=0.15, color=INK)
        lhs.next_to(brace, LEFT, buff=0.2)                 # centred vertically on the brace
        VGroup(lhs, brace, c1, c2).move_to(np.array([0, 1.5, 0]))
        YD = -0.6
        P1, P2 = np.array([-1.7, YD, 0]), np.array([1.7, YD, 0])
        dline = Line(np.array([-3.0, YD, 0]), np.array([3.0, YD, 0]), color=MUTED, stroke_width=W_AXIS)
        d1, d2 = point(P1, INK), point(P2, INK)
        lx1 = formula("x_1", size=F_LABEL).next_to(P1, DOWN, buff=0.38)
        lx2 = formula("x_2", size=F_LABEL).next_to(P2, DOWN, buff=0.38).align_to(lx1, DOWN)
        up_arr = Arrow(P1 + UP * 0.25, P2 + UP * 0.25, color=OBJ1, stroke_width=3, buff=0.05,
                       max_tip_length_to_length_ratio=0.07)
        dn_arr = Arrow(P2 + DOWN * 0.25, P1 + DOWN * 0.25, color=OBJ2, stroke_width=3, buff=0.05,
                       max_tip_length_to_length_ratio=0.07)

        # 1620.66 "geometrically, how do you talk about the distance between x1 and x2?"
        self.cue(45.38, 46.88, Create(dline), Write(lhs))
        # 1623.48 "x1" / 1624.08 "x2"
        self.cue(48.20, 48.75, FadeIn(d1, scale=1.5), FadeIn(lx1))
        self.cue(48.80, 49.40, FadeIn(d2, scale=1.5), FadeIn(lx2))
        # 1625.00 "if you're going this way"
        self.cue(49.72, 50.72, GrowArrow(up_arr))
        # 1628.58 "x2 minus x1"
        self.cue(53.30, 54.60, GrowFromCenter(brace), Write(c1))
        # 1630.84 "If you're going the other way"
        self.cue(55.56, 56.56, GrowArrow(dn_arr))
        # 1634.98 "it's x1 minus x2"
        self.cue(59.70, 60.90, Write(c2))
        # 1641.44 "just the magnitude of the difference"
        self.cue(66.16, 67.36, Indicate(VGroup(c1, c2), color=BUILD, scale_factor=1.08))

        # 1650.20 "the concept of absolute value"
        head3 = Tex("Absolute value", font_size=F_TITLE, color=GOLD_T).to_edge(UP, buff=0.4)
        dist = others(self, head2)
        self.cue(74.30, 74.80, *[FadeOut(m) for m in dist])
        self.cue(74.92, 75.92, ReplacementTransform(head2, head3))
        # 1652.56 "one of the most critical analytical geometric topics"
        self.cue(77.28, 78.28, Indicate(head3, color=GOLD_T, scale_factor=1.06))

        # ---- The definition (board 4, right half, top), centred ----
        dfn = formula(r"|x_1-x_2|", "=", "+", r"\sqrt{(x_1-x_2)^2}", size=F_MAIN)
        dfn.move_to(np.array([0, 1.0, 0]))
        sq = dfn[3]
        # 1662.14 "written with vertical bars here, x1 minus x2"
        self.cue(86.86, 88.26, Write(dfn[0]))
        # 1666.82 "to be" / 1667.40 "the positive" / 1667.82 "square root"
        self.cue(91.54, 92.04, Write(dfn[1]))
        self.cue(92.12, 92.52, Write(dfn[2]))
        self.cue(92.54, 93.54, Create(sq[0]), Create(sq[1]))
        # 1669.12 "of x1 minus x2" / 1670.30 "squared"
        self.cue(93.84, 94.94, Write(sq[2:9]))
        self.cue(95.02, 95.62, Write(sq[9]))
        # 1671.12 key result
        dbox = boxed(dfn)
        self.cue(95.84, 96.84, Create(dbox))
        # 1673.98 "when you square and then take the positive square root"
        self.cue(98.70, 99.90, Indicate(VGroup(dfn[2], sq), **hl))

        # Plain-English reading (spoken, not on the board)
        e1 = Tex(r"If $x_1-x_2>0$: nothing is changed", font_size=F_BODY, color=INK)
        e2a = Tex(r"If $x_1-x_2<0$:", font_size=F_BODY, color=INK)
        e2b = Tex(r"the sign is changed", font_size=F_BODY, color=INK)
        e2 = VGroup(e2a, e2b).arrange(RIGHT, buff=0.15)
        expl = VGroup(e1, e2).arrange(DOWN, buff=0.3, aligned_edge=LEFT)
        expl.next_to(dbox, DOWN, buff=0.5)
        # 1681.02 "If it's positive here, you haven't changed anything"
        self.cue(105.74, 107.24, Write(e1))
        # 1684.06 "if x1 minus x2 were negative"
        self.cue(108.78, 109.98, Write(e2a))
        # 1690.16 "change the sign"
        self.cue(114.88, 115.98, Write(e2b))
        # end of the sentence: only the definition stays for segment 16
        self.cue(116.70, 117.20, FadeOut(expl))

        self.head = head3
        self.until(DURATION)
