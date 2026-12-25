"""
Lecture 3, sequence 23 - Closing: a function and its inverse express the same information in two ways.
No board: spoken only.
Source: work/audio.mp3, [2384.54 s, 2415.50 s], target duration 30.96 s.
Times below are local: t_local = t_abs - 2384.54 (faster-whisper word timestamps, work/timestamps.json).

local  | abs     | spoken cue                                                  | visual action
  0.00 | 2384.54 | "this is all we're going to say about inverse functions"    | last drawing of seg22 kept
 13.90 | 2398.44 | (pause before "The important point to remember")            | the drawing leaves
 16.90 | 2401.44 | "a function and its inverse function"                       | Write y = f(x) <=> x = f^-1(y)
 18.90 | 2403.44 | "give us two different ways of expressing the same information" | Write the sentence
 25.20 | 2409.74 | "whichever one happens to be to our advantage"              | Indicate y = f(x), then x = f^-1(y)
 28.50 | 2413.04 | "Well, until next time, goodbye."                           | gold box; the frame holds
 30.96 | 2415.50 | (end of the lecture speech)                                 | end

Off-board (to report): everything after 14 s; the equivalence y = f(x) <=> x = f^-1(y) comes from board 1, the
sentence is spoken.
"""

import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "assets"))
from manim import *
from charte import *

T0 = 2384.54      # absolute start of the sequence in audio.mp3
DURATION = 30.96  # 2415.50 - 2384.54


class Lecture03Seg23(Scene):
    def until(self, t):
        """Attend jusqu'au temps local t (s), cale sur la table des reperes."""
        dt = t - self.renderer.time
        if dt > 1 / 60:
            self.wait(dt)

    def cue(self, start, end, *anims):
        self.until(start)
        self.play(*anims, run_time=end - start)

    def construct(self):
        # ---- Final state of seg22 ----
        prev = final_state(__file__, 22)
        self.add(*prev.mobjects)
        head = prev.head
        self.cue(13.90, 14.50, *[FadeOut(m) for m in others(self, head)])

        # 2401.44 "a function and its inverse function"
        eq = formula("y=f(x)", r"\quad\Longleftrightarrow\quad", "x=f^{-1}(y)", size=F_MAIN)
        eq[0].set_color(OBJ1)
        eq[2].set_color(OBJ2)
        eq.move_to(np.array([0, 0.75, 0]))
        self.cue(16.70, 17.70, Write(eq[0]))
        self.cue(17.70, 18.80, Write(eq[1:]))
        # 2403.44 "give us two different ways of expressing the same information"
        say = VGroup(Tex("A function and its inverse give us two different ways", font_size=F_BODY),
                     Tex("of expressing the same information.", font_size=F_BODY)).arrange(DOWN, buff=0.18).move_to(np.array([0, -0.75, 0]))
        self.cue(18.90, 21.10, Write(say[0]))
        self.cue(21.20, 23.20, Write(say[1]))
        # 2408.64 "we can use whichever one happens to be to our advantage."
        self.cue(24.60, 25.90, Indicate(eq[0], color=OBJ1, scale_factor=1.15))
        self.cue(26.00, 27.30, Indicate(eq[2], color=OBJ2, scale_factor=1.15))
        self.cue(27.70, 28.70, Create(boxed(eq)))

        self.head = head
        self.keep = SimpleNamespace()
        self.until(DURATION)
