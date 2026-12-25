"""
Lecture 2, sequence 4 - What the definition does NOT require: surplus elements of B,
and two elements of A sharing one image. Board 1 (left diagram): work/boards/tableau1.png.
Source: work/audio.mp3, [190.26 s, 244.88 s], target duration 54.62 s.
Times below are local: t_local = t_abs - 190.26 (faster-whisper word timestamps, work/timestamps.json).

local  | abs     | spoken cue                                                    | visual action
 0.00  | 190.26  | "Also, notice that when we say"                               | final state of seg02 already on screen
 2.46  | 192.72  | "that each element of A"                                      | Indicate "each a in A" in the definition
 4.62  | 194.88  | "is assigned to an element of B,"                             | Indicate "an element b in B"
10.80  | 201.06  | "we do not insist that all of B be used up."                  | Write item (i) in the right column
16.04  | 206.30  | "here's some surplus B's"                                     | FadeIn the surplus element of B (+ muted "surplus")
17.60  | 207.86  | "over here"                                                   | Indicate the surplus element
18.32  | 208.58  | "which are not used up by A's with respect to f."            | Indicate the three arrows
23.64  | 213.90  | "whereas we prohibit the same A from having two images"       | Indicate the middle element of A (red, reminder of seg02)
29.82  | 220.08  | "we do not prohibit one B from being the image"               | Write item (ii) in the right column
33.28  | 223.54  | "the image of two different elements in A."                   | Redirect the middle arrow onto the top element of B
39.28  | 229.54  | "both of these elements here"                                 | Indicate the two top elements of A
42.12  | 232.38  | "are assigned to the same element in B"                       | Circle the shared image (as on the board)
45.60  | 235.86  | "there certainly is no violation of our definition"           | Write "No violation of our definition" + Indicate the box
48.94  | 239.20  | "each element here"                                           | Indicate the three elements of A
51.02  | 241.28  | "was assigned to an element here."                            | Indicate the two images in B
53.14  | 243.40  | (end of "here.")                                              | FadeOut right column and "surplus"
54.62  | 244.88  | (start of segment 04: "By the way, ...")                      | end

Differences from the board (to report):
- Elements are dots, not crosses (continuity with seg02).
- The middle element of B from seg02 disappears with the redirection, so B ends with a single
  unused element, as on the board.
- Right-column texts and the "surplus" label are quotations of the speech, not on the board.
"""

import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "assets"))
from manim import *
from charte import *

T0 = 190.26         # absolute start of the sequence in audio.mp3
DURATION = 54.62    # 244.88 - 190.26


def fn_arrow(start, end, color=OBJ1, angle=-0.35):
    """Fleche courbe (bombee vers le haut) d'un element de A vers un element de B."""
    return CurvedArrow(start, end, angle=angle, color=color, stroke_width=3, tip_length=0.18)


class Lecture02Seg03(Scene):
    def until(self, t):
        """Attend jusqu'au temps local t (s), cale sur la table des reperes."""
        dt = t - self.renderer.time
        if dt > 1 / 60:
            self.wait(dt)

    def cue(self, start, end, *anims):
        self.until(start)
        self.play(*anims, run_time=end - start)

    def construct(self):
        # ---- Final state of seg02 ----
        prev = final_state(__file__, 2)
        self.add(*prev.mobjects)
        k = prev.keep
        l3, frame, cb, pa, pb = k.l3, k.frame, k.cb, k.pa, k.pb
        dots_a, dots_b, arrows = k.dots_a, k.dots_b, k.arrows

        col_x = 4.3

        # 192.72 "that each element of A"
        self.cue(2.46, 3.66, Indicate(VGroup(l3[1], l3[2]), color=OBJ1, scale_factor=1.15))
        # 194.88 "is assigned to an element of B,"
        self.cue(4.62, 6.12, Indicate(l3[3], color=OBJ1, scale_factor=1.1))

        # ---- (i) surplus elements of B ----
        item1 = body(r"We do not insist that\\all of $B$ be used up", INK, F_LABEL)
        item1.move_to(np.array([col_x, -0.35, 0]))
        # 201.06 "we do not insist that all of B be used up."
        self.cue(10.80, 14.14, Write(item1))

        ps = cb + np.array([0.65, 0.35, 0])
        surplus = point(ps, INK)
        lab_s = body("surplus", MUTED, 22).next_to(surplus, DOWN, buff=0.12)
        # 206.30 "here's some surplus B's"
        self.cue(16.04, 17.04, FadeIn(surplus, scale=2), FadeIn(lab_s))
        # 207.86 "over here"
        self.cue(17.60, 18.32, Indicate(surplus, color=BUILD, scale_factor=2))
        # 208.58 "which are not used up by A's with respect to f."
        self.cue(18.32, 21.54, Indicate(arrows, color=OBJ1, scale_factor=1.05))

        # ---- (ii) two elements of A, one image ----
        # 213.90 "whereas we prohibit the same A from having two different images in B"
        self.cue(23.64, 24.64, Indicate(dots_a[1], color=WRONG, scale_factor=1.8))

        item2 = body(r"We do not prohibit one $B$\\from being the image of\\two different elements in $A$",
                     INK, F_LABEL)
        item2.next_to(item1, DOWN, buff=0.45)
        # 220.08 "we do not prohibit one B from being the image"
        self.cue(29.82, 33.28, Write(item2))

        new_mid = fn_arrow(pa[1] + RIGHT * 0.12, pb[0] + np.array([-0.11, -0.06, 0]), angle=-0.2)
        # 223.54 "the image of two different elements in A."
        self.cue(33.28, 35.38, ReplacementTransform(arrows[1], new_mid), FadeOut(dots_b[1]))
        arrows = VGroup(arrows[0], new_mid, arrows[2])

        # 229.54 "both of these elements here"
        self.cue(39.28, 40.42, *[Indicate(d, color=OBJ1, scale_factor=1.8) for d in dots_a[:2]])
        ring = Circle(radius=0.22, color=BUILD, stroke_width=3).move_to(pb[0])
        # 232.38 "are assigned to the same element in B"
        self.cue(42.12, 43.70, Create(ring))

        verdict = body("No violation of our definition", OBJ2, F_LABEL)
        verdict.next_to(item2, DOWN, buff=0.45)
        # 235.86 "there certainly is no violation of our definition"
        self.cue(45.60, 48.14, Write(verdict), Indicate(frame, color=GOLD_T, scale_factor=1.03))
        # 239.20 "each element here"
        self.cue(48.94, 50.46, LaggedStart(*[Indicate(d, color=OBJ1, scale_factor=1.8) for d in dots_a],
                                          lag_ratio=0.3))
        # 241.28 "was assigned to an element here."
        self.cue(51.02, 52.82, *[Indicate(d, color=OBJ1, scale_factor=1.8) for d in (dots_b[0], dots_b[2])])

        # 243.40 end of "here." -> clean diagram for segment 04
        self.cue(53.14, 53.94, FadeOut(VGroup(item1, item2, verdict, lab_s)))
        self.head = prev.head
        self.keep = SimpleNamespace(**{**vars(k), "arrows": arrows, "surplus": surplus, "ring": ring,
                                       "hit": VGroup(dots_b[0], dots_b[2])})

        self.until(DURATION)
