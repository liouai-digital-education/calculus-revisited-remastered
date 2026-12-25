"""
Lecture 1 — Segment 05: "Analytic / Geometric Dictionary"
Audio source: seg05_audio_cut.mp3, interval [334.00s, 382.76s] (target duration: 48.76s)
Reference: Blackboard 1, lower section under "POINTS AND ORDERED PAIRS" (lecture1_photos.pdf p. 1)
Transcription & timings: faster-whisper (lecture1_whisper_timestamps.json)

Authentic Blackboard content:
    greater than  { higher than
                  { to the right of
    increasing   ---> rising

Layout & Design upgrades:
- Authentic curly brace grouping "higher than" and "to the right of" to "greater than".
- Reference coordinate system on the right showing (2,3) and (3,2) with comparative guidelines (3 > 2).
- Clean semantic color palette: Teal for (2,3)/higher, Red/Coral for (3,2)/to the right, Green for rising.
- All elements kept above y = -1.80 to ensure 100% subtitle clearance.
- Visual transition bridge ("Functions and Graphs") connecting Function (Analytic) <---> Graph (Geometric).
"""

# Révision charte : les temps de cue() ci-dessous font foi (secondes depuis le début de la séquence).

import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "assets"))
from manim import *
from charte import *


class Lecture1Seg05(Scene):
    def until(self, t):
        """Attend jusqu'au temps local t (s), calé sur la table des repères."""
        dt = t - self.renderer.time
        if dt > 1 / 60:
            self.wait(dt)

    def cue(self, start, end, *anims):
        self.until(start)
        self.play(*anims, run_time=end - start)

    def construct(self):
        head = title("Analytic / geometric dictionary")
        col_ana = body("Analytic", OBJ1, F_SECTION).move_to([0.6, 1.9, 0])
        col_geo = body("Geometric", OBJ2, F_SECTION).move_to([4.6, 1.9, 0])

        ax = axes([-1, 5, 1], [-1, 5, 1], 5.0, 4.6).move_to([-3.4, -0.3, 0])
        names = VGroup(*axis_names(ax))
        nums = VGroup()
        for k in range(1, 5):
            nums.add(formula(str(k), color=MUTED, size=F_LABEL).next_to(ax.c2p(k, 0), DOWN, buff=0.15),
                     formula(str(k), color=MUTED, size=F_LABEL).next_to(ax.c2p(0, k), LEFT, buff=0.15))

        def pt(a, b, color):
            p = ax.c2p(a, b)
            lines = VGroup(guide(ax.c2p(a, 0), p, color), guide(ax.c2p(0, b), p, color))
            dot = point(p, color)
            lab = formula(f"({a}, {b})", color=color, size=F_LABEL).next_to(dot, UR, buff=0.1)
            return VGroup(lines, dot, lab)

        g23, g32 = pt(2, 3, OBJ1), pt(3, 2, OBJ2)
        graph = VGroup(ax, names, nums, g23, g32)
        self.cue(0.0, 3.84, Write(head), FadeIn(col_ana), FadeIn(col_geo), Create(graph))

        greater = body("Greater than").move_to([0.6, 0.6, 0])
        self.cue(3.84, 5.54, Write(greater))
        higher = body("Higher than", OBJ1).move_to([4.6, 1.0, 0])
        right = body("To the right of", OBJ2).move_to([4.6, 0.2, 0])
        brace = Brace(VGroup(higher, right), LEFT, buff=0.25, color=MUTED)
        self.cue(6.14, 7.98, Create(brace))

        def span(a, b, color):
            return DoubleArrow(a, b, buff=0, stroke_width=3, tip_length=0.15, color=color)

        up = span(ax.c2p(2, 2), ax.c2p(2, 3), OBJ1)
        up_note = formula("3 > 2", color=OBJ1, size=F_LABEL).next_to(up, LEFT, buff=0.1)
        self.cue(7.98, 12.08, Write(higher), Create(up), Write(up_note), Indicate(g23[1], color=None))
        across = span(ax.c2p(2, 2), ax.c2p(3, 2), OBJ2)
        across_note = formula("3 > 2", color=OBJ2, size=F_LABEL).next_to(across, DOWN, buff=0.15)
        self.cue(14.42, 19.18, Write(right), Create(across), Write(across_note), Indicate(g32[1], color=None))
        self.cue(19.18, 21.68, Indicate(VGroup(higher, right), scale_factor=1.06, color=None))
        self.cue(24.66, 27.86, Indicate(col_geo, scale_factor=1.1, color=None),
                 Indicate(brace, scale_factor=1.05, color=None))

        increasing = body("Increasing").move_to([0.6, -1.0, 0])
        self.cue(28.50, 29.46, Write(increasing))
        arrow = link([1.8, -1.0, 0], [3.8, -1.0, 0])
        self.cue(29.46, 31.04, GrowArrow(arrow))
        rising = body("Rising", OBJ2).move_to([4.6, -1.0, 0])
        self.cue(31.04, 31.98, Write(rising))
        more = body(r"\ldots and many more to come as we go along", MUTED, F_LABEL).move_to([2.8, -2.2, 0])
        self.cue(32.42, 37.58, Write(more))

        # 38.18 transition "functions ... and graphs"
        bridge = body("Functions and graphs", size=F_TITLE).set_color(GOLD_T).to_edge(UP, buff=0.4)
        question = body("What is the relationship between functions and graphs?").move_to(UP * 1.4)

        def card(name, kind, color, x):
            box = RoundedRectangle(height=1.5, width=3.2, corner_radius=0.15, color=color, stroke_width=W_FRAME)
            inside = VGroup(body(name, color, F_SECTION), body(kind, MUTED, F_LABEL)).arrange(DOWN, buff=0.2)
            return VGroup(box, inside).move_to([x, -0.6, 0])

        f_card = card("Function", "(Analytic)", OBJ1, -3.2)
        g_card = card("Graph", "(Geometric)", OBJ2, 3.2)
        both = DoubleArrow(f_card.get_right(), g_card.get_left(), buff=0.25, color=INK,
                           stroke_width=3, tip_length=0.18)
        everything = VGroup(head, col_ana, col_geo, greater, brace, higher, right, increasing,
                            arrow, rising, more, graph, up, up_note, across, across_note)
        self.cue(38.18, 40.18, FadeOut(everything))
        self.cue(40.18, 45.02, Write(bridge), FadeIn(question), Create(f_card), Create(g_card), Create(both))
        self.cue(45.60, 47.18, *[Indicate(m, scale_factor=1.05, color=None) for m in (f_card, g_card, both)])
        self.until(48.76)
