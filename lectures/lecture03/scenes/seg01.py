"""
Lecture 3, sequence 1 - Introduction: inverse functions, a follow-up to one-to-one and onto.
ON NO BOARD: the passage is spoken only (medium shot of the professor).
Source: work/audio.mp3, [30.22 s, 64.52 s], target duration 34.30 s.
Times below are local: t_local = t_abs - 30.22 (faster-whisper word timestamps, work/timestamps.json).

local  | abs    | spoken cue                                                   | visual action
  0.00 | 30.22  | "Hi."                                                        | black
  2.02 | 32.24  | "is entitled Inverse Functions."                             | Write title at the centre
  7.40 | 37.62  | "natural follow-up to our lecture of last time"              | title -> top; sets A, B, elements
 10.10 | 40.32  | "when we talked briefly about"                               | blue arrows of f
 11.40 | 41.62  | "one-to-one and onto functions."                             | Write "One-to-one and onto"
 13.90 | 44.12  | "Inverse functions have a tremendous application"            | FadeOut the diagram
 16.80 | 47.02  | "as we progress through calculus."                           | Write "Calculus"
 23.10 | 53.32  | "inverse functions are valuable in their own right."         | Indicate title
 26.40 | 56.62  | "They are a pre-calculus topic."                             | Write "Pre-calculus" -> "Calculus"
 30.70 | 60.92  | "in the curriculum as approximately the first grade."        | Write "First grade" -> "Pre-calculus"
 34.30 | 64.52  | (start of segment 02)                                        | end

Off-board (to report): the A/B arrow diagram (recall of lecture 2) and the row
"First grade -> Pre-calculus -> Calculus" (spoken words only).
"""

import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "assets"))
from manim import *
from charte import *

T0 = 30.22         # absolute start of the sequence in audio.mp3
DURATION = 34.30   # 64.52 - 30.22


class Lecture03Seg01(Scene):
    def until(self, t):
        """Attend jusqu'au temps local t (s), cale sur la table des reperes."""
        dt = t - self.renderer.time
        if dt > 1 / 60:
            self.wait(dt)

    def cue(self, start, end, *anims):
        self.until(start)
        self.play(*anims, run_time=end - start)

    def construct(self):
        # 32.24 "is entitled Inverse Functions."
        head = title("Inverse functions")
        big = head.copy().scale(1.5).move_to(ORIGIN)
        self.cue(2.02, 3.82, Write(big))

        # ---- Recall of lecture 2: a one-to-one and onto function ----
        r = 1.15
        cA, cB = np.array([-2.0, 0.15, 0]), np.array([2.0, 0.15, 0])
        sA = Circle(radius=r, color=INK, stroke_width=W_CURVE - 1).move_to(cA)
        sB = Circle(radius=r, color=INK, stroke_width=W_CURVE - 1).move_to(cB)
        lA, lB = formula("A").next_to(sA, UP, buff=0.15), formula("B").next_to(sB, UP, buff=0.15)
        ys = (0.6, 0.0, -0.6)
        dA = VGroup(*[point(cA + UP * y, INK) for y in ys])
        dB = VGroup(*[point(cB + UP * y, INK) for y in ys])
        lf = formula("f", color=OBJ1).move_to(np.array([0, lA.get_y(), 0]))
        arrows = VGroup(*[Arrow(dA[i].get_center(), dB[j].get_center(), color=OBJ1, stroke_width=3,
                                buff=0.14, tip_length=0.18) for i, j in ((0, 1), (1, 0), (2, 2))])
        cap = body("One-to-one and onto").move_to(np.array([0, -1.75, 0]))
        # 37.62 "follow-up to our lecture of last time"
        self.cue(7.40, 8.40, ReplacementTransform(big, head))
        self.cue(8.45, 9.65, Create(sA), Create(sB), FadeIn(lA), FadeIn(lB), FadeIn(dA), FadeIn(dB))
        # 40.32 "when we talked briefly about"
        self.cue(10.10, 11.30, FadeIn(lf), LaggedStart(*[Create(a) for a in arrows], lag_ratio=0.25))
        # 41.62 "one-to-one and onto functions."
        self.cue(11.40, 12.60, Write(cap))
        # 44.12 "Inverse functions have a tremendous application"
        self.cue(13.90, 14.40, *[FadeOut(m) for m in others(self, head)])

        # ---- Where inverse functions appear ----
        def row(*names):
            words = [Tex(n, font_size=F_MAIN) for n in names]
            parts = [words[0]]
            for w in words[1:]:
                parts += [Arrow(LEFT * 0.6, RIGHT * 0.6, buff=0, color=MUTED, stroke_width=3, tip_length=0.18), w]
            line = VGroup(*parts).arrange(RIGHT, buff=0.35)
            for w in words:   # common baseline (first letter has no descender)
                w.shift(UP * (words[-1][0][0].get_bottom()[1] - w[0][0].get_bottom()[1]))
            return line

        r1, r2, r3 = row("Calculus"), row("Pre-calculus", "Calculus"), row("First grade", "Pre-calculus", "Calculus")
        # 47.02 "as we progress through calculus."
        self.cue(16.80, 17.80, Write(r1))
        # 53.32 "inverse functions are valuable in their own right."
        self.cue(23.10, 24.50, Indicate(head, color=GOLD_T, scale_factor=1.12))
        # 56.62 "They are a pre-calculus topic."
        self.cue(26.40, 27.70, Transform(r1[0], r2[2]), LaggedStart(Write(r2[0]), GrowArrow(r2[1]), lag_ratio=0.5))
        # 60.92 "in the curriculum as approximately the first grade."
        self.cue(30.70, 31.60, Transform(r1[0], r3[4]), Transform(r2[0], r3[2]), Transform(r2[1], r3[3]))
        self.cue(32.20, 33.60, LaggedStart(Write(r3[0]), GrowArrow(r3[1]), lag_ratio=0.5))

        self.head = head
        self.keep = SimpleNamespace()
        self.until(DURATION)
