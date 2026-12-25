"""
Lecture 3, sequence 2 - "Switch in emphasis": 2+3=5 and 5-3=2; subtraction as the inverse of addition.
Board 1 (left): "Switch in Emphasis"; 5-3 = 2 (arrow under the 2); 2+3 = 5 (arrow under the 5);
3+(5-3) = 5 with (5-3) marked and "2" written below it.
Source: work/audio.mp3, [64.52 s, 167.82 s], target duration 103.30 s.
Times below are local: t_local = t_abs - 64.52 (faster-whisper word timestamps, work/timestamps.json).

local  | abs    | spoken cue                                                   | visual action
  0.20 | 64.72  | "roughly speaking"                                           | FadeOut the row of seg01
  5.90 | 70.42  | "a switch in emphasis."                                      | Write subtitle "Switch in emphasis"
 14.76 | 79.28  | "2 plus 3 equals 5"                                          | Write 2+3=5
 17.00 | 81.52  | "or that 5 minus 3 equals 2."                                | Write 5-3=2
 20.40 | 84.92  | "say the same thing"                                         | Write <=> between them
 22.80 | 87.32  | "but with a change in emphasis."                             | Indicate subtitle
 26.20 | 90.72  | "2 is being emphasized here"                                 | arrow under the 2
 29.60 | 94.12  | "while 5 is being emphasized here."                          | arrow under the 5
 36.70 | 101.22 | "subtraction being the inverse of addition."                 | Write the sentence
 52.30 | 116.82 | "if you know how to add"                                     | Indicate 2+3=5
 57.00 | 121.52 | "you automatically know how to subtract."                    | Indicate 5-3=2
 60.20 | 124.72 | "the old changemaking technique"                             | FadeOut all; empty frame for the drawing
 65.00 | 129.52 | "making a purchase"                                          | bar "Purchase"
 66.20 | 130.72 | "paying for the purchase."                                   | bar "Bill" above it
 68.10 | 132.62 | "when you receive your change"                               | dashed gap "Change"
 74.80 | 139.32 | "he adds on to the amount of the purchase"                   | Indicate "Purchase", pieces added one by one
 81.60 | 146.12 | "In other words"                                             | FadeOut the bars
 86.80 | 151.32 | "5 minus 3"                                                  | Write (5-3)
 89.90 | 154.42 | "That number, which must be added on to 3"                   | Write 3+
 92.95 | 157.47 | "to give 5."                                                 | Write =5; brace and 2 under (5-3)
 97.04 | 161.56 | "subtraction is the inverse of addition."                    | Write the sentence
 99.76 | 164.28 | "Once we know how to add, we automatically know ..."         | 2+3=5 => 5-3=2 above
103.30 | 167.82 | (start of segment 03)                                        | end

Off-board (to report): the change-making bars (no amounts, as Gross gives none), the sentence
"Subtraction is the inverse of addition" (spoken), the symbols <=> and =>.
The two equations are placed in spoken order (the board has 5-3=2 on the left); the board underline
of (5-3) is a brace.
"""

import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "assets"))
from manim import *
from charte import *

T0 = 64.52          # absolute start of the sequence in audio.mp3
DURATION = 103.30   # 167.82 - 64.52


class Lecture03Seg02(Scene):
    def until(self, t):
        """Attend jusqu'au temps local t (s), cale sur la table des reperes."""
        dt = t - self.renderer.time
        if dt > 1 / 60:
            self.wait(dt)

    def cue(self, start, end, *anims):
        self.until(start)
        self.play(*anims, run_time=end - start)

    def construct(self):
        # ---- Final state of seg01 ----
        prev = final_state(__file__, 1)
        self.add(*prev.mobjects)
        head = prev.head
        self.cue(0.20, 0.70, *[FadeOut(m) for m in others(self, head)])

        # 70.42 "made a switch in emphasis."
        sub = body("``Switch in emphasis''", size=F_SECTION).next_to(head, DOWN, buff=0.35)
        self.cue(5.90, 7.30, Write(sub))

        # ---- Same statement, two emphases ----
        big = 60
        add = formula("2", "+", "3", "=", "5", size=big).move_to(np.array([-2.9, 0.7, 0]))
        minus = formula("5", "-", "3", "=", "2", size=big).move_to(np.array([2.9, 0.7, 0]))
        same = formula(r"\Longleftrightarrow", size=big).move_to(np.array([0, 0.7, 0]))

        def pointer(m):
            p = np.array([m.get_x(), m.get_bottom()[1] - 0.18, 0])
            return Arrow(p + DOWN * 0.75, p, buff=0, color=BUILD, stroke_width=4, tip_length=0.2)

        # 79.28 "2 plus 3 equals 5"
        self.cue(14.76, 16.26, Write(add))
        # 81.52 "or that 5 minus 3 equals 2."
        self.cue(17.00, 18.60, Write(minus))
        # 84.92 "say the same thing"
        self.cue(20.40, 21.40, Write(same))
        # 87.32 "but with a change in emphasis."
        self.cue(22.80, 24.10, Indicate(sub, color=INK, scale_factor=1.12))
        up2, up5 = pointer(minus[4]), pointer(add[4])
        # 90.72 "2 is being emphasized here"
        self.cue(26.20, 27.40, GrowArrow(up2), minus[4].animate.set_color(BUILD))
        # 94.12 "while 5 is being emphasized here."
        self.cue(29.60, 30.80, GrowArrow(up5), add[4].animate.set_color(BUILD))

        rule = body("Subtraction is the inverse of addition", size=F_MAIN).move_to(np.array([0, -1.7, 0]))
        # 101.22 "subtraction being the inverse of addition."
        self.cue(36.70, 39.90, Write(rule))
        # 116.82 "if you know how to add"
        self.cue(52.30, 53.70, Indicate(add, color=None, scale_factor=1.12))
        # 121.52 "you automatically know how to subtract."
        self.cue(57.00, 58.60, Indicate(minus, color=None, scale_factor=1.12))

        # ---- Changemaking ----
        # 124.72 "the old changemaking technique"
        self.cue(60.20, 60.70, *[FadeOut(m) for m in others(self, head, sub)])
        h, x0, w_bill, w_buy = 0.62, -3.2, 8.0, 4.8
        y_bill, y_buy = 0.75, -0.55

        def bar(x, w, y, color):
            return Rectangle(width=w, height=h, color=color, stroke_width=3, fill_color=color,
                             fill_opacity=0.25).move_to(np.array([x + w / 2, y, 0]))

        buy, bill = bar(x0, w_buy, y_buy, OBJ1), bar(x0, w_bill, y_bill, INK)
        l_buy = body("Purchase", OBJ1).next_to(buy, LEFT, buff=0.3)
        l_bill = body("Bill").next_to(bill, LEFT, buff=0.3)
        l_buy.set_x(l_bill.get_right()[0] - l_buy.width / 2)
        x1 = x0 + w_buy
        gap = DashedVMobject(Rectangle(width=w_bill - w_buy, height=h, color=OBJ2, stroke_width=2)
                             .move_to(np.array([x1 + (w_bill - w_buy) / 2, y_buy, 0])), num_dashes=40)
        l_gap = body("Change", OBJ2).next_to(gap, DOWN, buff=0.25)
        figure = VGroup(buy, bill, l_buy, l_bill, gap, l_gap)
        # 129.52 "making a purchase"
        self.cue(65.00, 66.00, Create(buy), FadeIn(l_buy))
        # 130.72 "paying for the purchase."
        self.cue(66.20, 67.30, Create(bill), FadeIn(l_bill))
        # 132.62 "when you receive your change"
        self.cue(68.10, 69.20, Create(gap), FadeIn(l_gap))
        # 139.32 "he adds on to the amount of the purchase"
        self.cue(74.80, 76.60, Indicate(l_buy, color=OBJ1, scale_factor=1.15))
        # 141.52 "the amount necessary to make up the denomination of the bill"
        widths = (0.4, 0.8, 2.0)
        pieces, x = VGroup(), x1
        for w in widths:
            pieces.add(bar(x, w, y_buy, OBJ2))
            x += w
        self.cue(77.00, 80.90, LaggedStart(*[GrowFromEdge(p, LEFT) for p in pieces], lag_ratio=0.9))
        # 146.12 "In other words, what we're saying here is"
        self.cue(81.60, 82.10, FadeOut(figure), FadeOut(pieces))

        # ---- 5-3 is what must be added on to 3 to give 5 ----
        eq = formula("3", "+", "(5-3)", "=", "5", size=big).move_to(np.array([0, 0.0, 0]))
        eq[2].set_color(OBJ2)
        brace = Brace(eq[2], DOWN, buff=0.12, color=MUTED)
        two = formula("2", color=OBJ2, size=F_MAIN).next_to(brace, DOWN, buff=0.12)
        # 151.32 "5 minus 3 as being what?"
        self.cue(86.80, 88.30, Write(eq[2]))
        # 154.42 "That number, which must be added on to 3"
        self.cue(89.90, 92.60, LaggedStart(Indicate(eq[2], color=OBJ2, scale_factor=1.12),
                                           Write(eq[0:2]), lag_ratio=0.8))
        # 157.47 "to give 5."
        self.cue(92.95, 94.15, Write(eq[3:]))
        self.cue(94.50, 95.60, GrowFromCenter(brace), FadeIn(two))
        # 161.56 "subtraction is the inverse of addition."
        rule2 = rule.copy().move_to(np.array([0, -2.2, 0]))
        self.cue(97.04, 98.94, Write(rule2))
        # 164.28 "Once we know how to add, we automatically know how to subtract."
        add2 = formula("2", "+", "3", "=", "5", size=F_MAIN)
        minus2 = formula("5", "-", "3", "=", "2", size=F_MAIN)
        imp = formula(r"\Longrightarrow", size=F_MAIN)
        VGroup(add2, imp, minus2).arrange(RIGHT, buff=0.6).move_to(np.array([0, 1.35, 0]))
        self.cue(99.76, 100.76, Write(add2))
        self.cue(101.06, 102.56, LaggedStart(Write(imp), Write(minus2), lag_ratio=0.4))

        self.head = head
        self.keep = SimpleNamespace(sub=sub)
        self.until(DURATION)
