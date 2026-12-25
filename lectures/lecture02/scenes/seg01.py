"""
Lecture 2, sequence 1 - Introduction (spoken only, no board).
Source: work/audio.mp3, [42.38 s, 91.80 s], target duration 49.42 s.
Times below are local: t_local = t_abs - 42.38 (faster-whisper word timestamps, work/timestamps.json).

local  | abs    | spoken cue                                             | visual action
 2.38  | 44.76  | "Our lesson today concerns functions."                 | Write title "Functions"
 7.18  | 49.56  | "where a course in calculus should usually begin."     | Write subtitle (muted)
11.96  | 54.34  | "a relationship between certain variables."            | Write the definition line
15.58  | 57.96  | "This is what we mean by a function"                   | Create gold box around it
20.56  | 62.94  | "with our emphasis on real variables and graphs"       | Write muted aside
23.10  | 65.48  | "And what we would like to do now..."                  | FadeOut everything but the title
28.92  | 71.30  | "from a more general point of view"                    | Write section header
31.18  | 73.56  | "the language of sets"                                 | Write item 1
38.04  | 80.42  | "a basic general definition of what a function is"     | GrowArrow + Write item 2
42.90  | 85.28  | "we will specialize"                                   | GrowArrow + FadeIn label "specialize"
44.80  | 87.18  | "functions of a real variable"                         | Write item 3
49.42  | 91.80  | (start of sequence 2)                                  | end

Nothing here is on a board: every on-screen text is a short quotation/paraphrase of the speech.
"""

import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "assets"))
from manim import *
from charte import *

T0 = 42.38          # absolute start of the sequence in audio.mp3
DURATION = 49.42    # 91.80 - 42.38


class Lecture02Seg01(Scene):
    def until(self, t):
        """Attend jusqu'au temps local t (s), calé sur la table des repères."""
        dt = t - self.renderer.time
        if dt > 1 / 60:
            self.wait(dt)

    def cue(self, start, end, *anims):
        self.until(start)
        self.play(*anims, run_time=end - start)

    def construct(self):
        # 44.76 "Our lesson today concerns functions."
        head = title("Functions")
        self.cue(2.38, 3.38, Write(head))

        # 49.56 "where a course in calculus should usually begin."
        sub = body("Where a course in calculus should usually begin", MUTED, F_SECTION)
        sub.next_to(head, DOWN, buff=0.4)
        self.cue(7.18, 8.68, Write(sub))

        # 54.34 "a relationship between certain variables."
        definition = body(r"A function: a relationship between certain variables", size=F_MAIN)
        definition.move_to(UP * 0.4)
        self.cue(11.96, 13.46, Write(definition))

        # 57.96 "This is what we mean by a function"
        frame = boxed(definition)
        self.cue(15.58, 16.58, Create(frame))

        # 62.94 "with our emphasis on real variables and graphs"
        aside = body("In particular: real variables and graphs", MUTED)
        aside.next_to(frame, DOWN, buff=0.6)
        self.cue(20.56, 22.06, Write(aside))

        # 65.48 "And what we would like to do now..."
        self.cue(23.10, 23.60, FadeOut(VGroup(sub, definition, frame, aside)))

        # 71.30 "from a more general point of view"
        header = body("A more general point of view", size=F_SECTION)
        header.next_to(head, DOWN, buff=0.4)
        self.cue(28.92, 30.12, Write(header))

        sets = body("The language of sets")
        general = body("Basic general definition of a function")
        real = body("Functions of a real variable")
        column = VGroup(sets, general, real).arrange(DOWN, buff=1.0).move_to(DOWN * 0.55)
        a1 = link(sets.get_bottom(), general.get_top(), MUTED)
        a2 = link(general.get_bottom(), real.get_top(), MUTED)
        spec = body("specialize", MUTED, F_LABEL).next_to(a2, RIGHT, buff=0.25)

        # 73.56 "the language of sets"
        self.cue(31.18, 32.18, Write(sets))
        # 80.42 "a basic general definition of what a function is"
        self.cue(38.04, 39.54, GrowArrow(a1), Write(general))
        # 85.28 "we will specialize"
        self.cue(42.90, 43.70, GrowArrow(a2), FadeIn(spec))
        # 87.18 "functions of a real variable"
        self.cue(44.80, 46.00, Write(real))
        self.head = head

        self.until(DURATION)
