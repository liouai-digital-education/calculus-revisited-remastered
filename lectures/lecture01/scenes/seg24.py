"""
Sequence 24 -- "Closure" (final recap of the lecture).
Source: lecture1_audio.mp3, interval [2211.28s, 2237.70s]
(target duration 26.42s; actual cut duration verified against
manim/lecture1_seg24_audio.mp3 via ffprobe = 00:00:26.42, deviation 0.00s).
Timestamps: faster-whisper word/segment-level timestamps,
lecture1_whisper_timestamps.json (same file as sequences 1-23).

Start bound (2211.28s) = start of "Again, this may seem a little bit
sketchy and rapid, but all we want to do is give the overview." --
immediately after sequence 23 ends (2210.72s, "...the same line.").

End bound (2237.70s) = end of "And so until next time, goodbye." --
the literal end of the professor's spoken lecture content (verified
against lecture1_whisper_timestamps.json: the very next segment after
this, at 2240.64s, is the OCW "Funding for the publication of this
video..." donation boilerplate, ending at 2258.72s, followed by
silence up to the file's total duration of 2261.23s per ffprobe).
That trailing OCW donation message is standard closing boilerplate
appended to every OCW recording, not lecture content -- exactly
analogous to the OCW opening disclaimer (0.00s-19.00s, "The following
content is provided under a Creative Commons license... visit MIT
OpenCourseWare at ocw.mit.edu.") that was likewise excluded before
sequence 1 begins (lecture1_seg01.py starts at 35.03s, well after the
opening boilerplate ends). For consistency with that established
convention, sequence 24 -- and the lecture reconstruction as a whole
-- ends at the professor's final word ("goodbye.", 2237.70s) and does
not animate the trailing OCW donation message.

Content basis: lecture1_analysis_english.md, Sequence 24 "Closure"
(recap of the opening thesis: identifying analytic results with
geometric pictures; referral to the textbook for detail). Original
transcript reference: Sec. 94. This is confirmed oral-only content --
no new board is introduced in this closing passage, so no board is
reconstructed here. The visual is a plain closing recap built from
motifs already used earlier in the lecture (the circle, the two
intersecting lines, the analytic/geometric duality established in
sequence 1), not new invented material.

Timing correspondence table (local time t_local = t_abs - 2211.28):

local_start | local_end | cue parlé (verbatim whisper)                                                                       | action visuelle
0.00        | 1.28      | "Again,"                                                                                            | FadeIn(header "Closing" small, top)
1.28        | 4.76      | "this may seem a little bit sketchy and rapid, but all we want to do is give the"                  | wait (silence visuelle)
4.76        | 5.40      | "overview."                                                                                         | Write(Text "the overview")
5.40        | 7.08      | "The reading assignment in the"                                                                     | wait
7.08        | 8.92      | "text goes into great detail"                                                                       | Write(Text "textbook -> further detail")
8.92        | 10.68     | "on the points that we've mentioned so far."                                                        | wait
10.68       | 11.12     | "But"                                                                                               | FadeOut(overview text, textbook text)
11.12       | 12.94     | "again, in summary, what"                                                                           | wait
12.94       | 14.44     | "our lesson was supposed to be today was"                                                           | Write(Text "OUR GOAL TODAY")
14.44       | 18.84     | "to indicate the importance of being able to"                                                       | wait
18.84       | 19.44     | "visualize"                                                                                         | FadeIn(small graph icon, left)
19.44       | 20.12     | "and to identify"                                                                                   | GrowArrow(double-headed arrow, left->right)
20.12       | 20.90     | "analytic"                                                                                          | Write(Text "ANALYTIC", left)
20.90       | 22.34     | "results with"                                                                                      | wait
22.34       | 22.96     | "geometric"                                                                                         | Write(Text "GEOMETRIC", right)
22.96       | 23.52     | "pictures."                                                                                         | FadeIn(Circle icon + crossing-lines icon, right)
23.52       | 24.48     | (silence)                                                                                           | wait
24.48       | 26.06     | "And so until next time,"                                                                           | FadeOut(recap group except title)
26.06       | 26.42     | "goodbye."                                                                                          | Write(Text "Goodbye.")

Nothing beyond these words is added: no invented board content, no
notation not already used earlier in the lecture (circle equation,
intersecting lines, analytic/geometric labels all recap sequence 1
and the board sequences already animated).

Revision (style charter + user requests): see assets/charte_graphique.md;
where the table above differs, the code prevails.
"""

from manim import *
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "assets"))
from charte import *


class Lecture1Seg24(Scene):
    def at(self, t):
        """Wait until local time t (seconds)."""
        d = t - self.renderer.time
        if d > 1 / 60:
            self.wait(d)

    def construct(self):
        head = title("Closing")
        self.play(FadeIn(head), run_time=0.5)

        overview = body("The overview", size=F_SECTION).move_to(UP * 0.9)
        self.at(4.76)
        self.play(Write(overview), run_time=0.8)
        textbook = body(r"Textbook $\to$ further detail", color=MUTED).move_to(DOWN * 0.6)
        self.at(7.08)
        self.play(Write(textbook), run_time=1.5)
        self.at(10.68)
        self.play(FadeOut(overview, textbook), run_time=0.44)

        goal = title("Our goal today")
        self.at(12.94)
        self.play(FadeOut(head), run_time=0.4)
        self.play(Write(goal), run_time=1.1)

        # Dictionary: system of equations | its graph
        ax = axes([-3, 3, 1], [-4, 5, 1], 3.4, 3.4).move_to([3.2, 0.2, 0])
        names = VGroup(*axis_names(ax))
        l1 = Line(ax.c2p(-1, -4), ax.c2p(2, 5), color=OBJ2, stroke_width=W_CURVE)
        l2 = Line(ax.c2p(-3, -2), ax.c2p(3, 4), color=OBJ2, stroke_width=W_CURVE)
        dot = point(ax.c2p(1, 2), INK)
        graph = VGroup(ax, names, l1, l2, dot)
        self.at(18.84)  # "visualize"
        self.play(FadeIn(graph), run_time=0.60)

        arrow = DoubleArrow([-1.1, -2.35, 0], [1.1, -2.35, 0], buff=0, color=INK,
                            stroke_width=3, tip_length=0.18)
        self.at(19.44)  # "and to identify"
        self.play(FadeIn(arrow), run_time=0.68)

        system = formula(r"\begin{cases} y = 3x-1 \\ y = x+1 \end{cases}",
                         color=OBJ1, size=F_MAIN).move_to([-3.2, 0.2, 0])
        analytic = body("Analytic", color=OBJ1, size=F_SECTION).move_to([-3.2, -2.35, 0])
        self.at(20.12)  # "analytic"
        self.play(Write(system), Write(analytic), run_time=0.9)

        geometric = body("Geometric", color=OBJ2, size=F_SECTION).move_to([3.2, -2.35, 0])
        self.at(22.34)  # "geometric pictures"
        self.play(Write(geometric), run_time=0.8)
        self.play(Indicate(VGroup(l1, l2), color=OBJ2, scale_factor=1.05), run_time=0.6)

        self.at(24.48)  # "And so until next time"
        self.play(FadeOut(goal, graph, arrow, system, analytic, geometric), run_time=1.0)
        goodbye = body("Goodbye.", size=F_MAIN)
        self.at(26.0)
        self.play(Write(goodbye), run_time=0.4)
        self.at(26.4)
