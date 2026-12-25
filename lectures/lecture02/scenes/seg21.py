"""
Lecture 2, sequences 28-29 - Conclusion on composition, then closing of the lecture.
Board 6 = bottom-right photo of work/boards/board3-1.png, RIGHT half, bottom (below "q(x) = 2x+1"):
  a left brace "{" grouping three lines, left-aligned, "=" roughly aligned:
      f(x)g(x) = 2x(x+1)
      f o g(x) = 2x+2        (written "f o g(x)", without parentheses around f o g)
      g o f(x) = 2x+1
  In the page image (1725 x 1350 px) the brace block sits at about x = 1285..1435, y = 910..1030.
  "fg != f o g != g o f" is NOT written on the board: the brace itself is the key result (gold frame).
  The closing remarks (from 2331.22 s) are spoken only.
Source: work/audio.mp3, [2288.30 s, 2358.98 s], target duration 70.68 s (speech ends with "goodbye";
the OCW credits from 2361.91 s are excluded).
Times below are local: t_local = t_abs - 2288.30 (faster-whisper word timestamps, work/timestamps.json).

Colours: f = blue (OBJ1), g = green (OBJ2), q = orange (BUILD), p = white (INK).
Product f(x)g(x): no colour of its own; its letters keep f blue / g green, as in "f(x)=2x, g(x)=x+1".

local  | abs      | spoken cue                                                    | visual action
  0.00 | 2288.30  | "In other words, what I'd like you to see"                    | FadeOut p = f o g ; gold p/q frame moves up
 11.46 | 2299.76  | "the composition of functions"                                | Indicate q = g o f
 25.16 | 2313.46  | "use the composition of functions"                            | Create brace ; Write f o g(x) = 2x+2
 27.04 | 2315.34  | "what you get depends"                                        | Write g o f(x) = 2x+1
 28.26 | 2316.56  | "on the order in which you combine them"                      | Indicate 2x+2 and 2x+1 ; Indicate a:b != b:a
 33.16 | 2321.46  | "that neither of these"                                       | Indicate f o g(x) and g o f(x) lines
 34.98 | 2323.28  | "is the same as this"                                         | Write f(x)g(x) = 2x(x+1) (top line)
 36.64 | 2324.94  | "That combining two functions"                                | Indicate f o g(x), g o f(x)
 39.76 | 2328.06  | "multiplying the outputs"                                     | Indicate f(x)g(x)
 41.32 | 2329.62  | "of two different functions"                                  | gold frame around the brace
 42.92 | 2331.22  | "Well, I think that's sort of enough of a mouthful"           | hold (settled board)
 49.22 | 2337.52  | "Our main aim today was"                                      | FadeOut board ; title -> "Closing"
 50.76 | 2339.06  | "to introduce functions"                                      | Write "Our main aim today: introduce functions"
 52.82 | 2341.12  | "the language that we're going to be using the rest of the way" | Write "the language we will be using the rest of the way"
 65.28 | 2353.58  | "We will deal more with specific calculus contexts"           | Write "Next time: specific calculus contexts"
 68.49 | 2356.79  | "But until next time"                                         | FadeOut closing texts
 69.20 | 2357.50  | "until next time, goodbye."                                   | Write "Goodbye." ; hold to the end
 70.68 | 2358.98  | end of speech                                                 | end

Off-board (to report): the title "Closing" and the three closing lines (spoken only), "Goodbye.",
the gold frame around the brace, the colours. "p = f o g" (board) is faded at the start to make room.

Revised after review (2026-12-24); this overrides the table above:
- the seg20 board is erased at 24.3 and the three lines are alone and centred, without the brace.
"""

import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "assets"))
from manim import *
from charte import *

T0 = 2288.30       # absolute start of the sequence in audio.mp3
DURATION = 70.68   # 2358.98 - 2288.30


class Lecture02Seg21(Scene):
    def until(self, t):
        """Attend jusqu'au temps local t (s), cale sur la table des reperes."""
        dt = t - self.renderer.time
        if dt > 1 / 60:
            self.wait(dt)

    def cue(self, start, end, *anims):
        self.until(start)
        self.play(*anims, run_time=end - start)

    def construct(self):
        prev = final_state(__file__, 20)
        self.add(*prev.mobjects)
        head = prev.head

        hl = dict(color=BUILD, scale_factor=1.08)

        # The three lines (board 6, right, bottom), centred, left-aligned, "=" aligned
        r1 = formula("f(x)", "g(x)", "=", "2x(x+1)", size=F_MAIN)
        r2 = formula("f", r"\circ", "g", "(x)", "=", "2x+2", size=F_MAIN)
        r3 = formula("g", r"\circ", "f", "(x)", "=", "2x+1", size=F_MAIN)
        r1[0].set_color(OBJ1); r1[1].set_color(OBJ2)
        r2[0].set_color(OBJ1); r2[2].set_color(OBJ2)
        r3[0].set_color(OBJ2); r3[2].set_color(OBJ1)
        rows = VGroup(r1, r2, r3).arrange(DOWN, buff=0.45, aligned_edge=LEFT)
        xeq = max(r[-2].get_left()[0] for r in rows)
        for r in rows:
            VGroup(*r[-2:]).shift(RIGHT * (xeq - r[-2].get_left()[0]))
        rows.move_to(np.array([0, 0.3, 0]))
        bbox = SurroundingRectangle(rows, color=GOLD_T, stroke_width=W_FRAME, buff=0.35)

        # 2299.76 "the composition of functions"
        self.cue(11.46, 12.46, Indicate(head, color=GOLD_T, scale_factor=1.06))
        # the seg20 board leaves just before the three lines
        self.cue(24.30, 24.80, *[FadeOut(m) for m in others(self, head)])

        # 2313.46 "use the composition of functions"
        self.cue(25.16, 26.36, Write(r2))
        # 2315.34 "what you get depends"
        self.cue(27.04, 28.04, Write(r3))
        # 2316.56 "on the order in which you combine them"
        self.cue(28.26, 29.26, Indicate(r2[-1], **hl), Indicate(r3[-1], **hl))
        # 2321.46 "that neither of these"
        self.cue(33.16, 34.16, Indicate(VGroup(r2, r3), **hl))
        # 2323.28 "is the same as this"
        self.cue(34.98, 36.18, Write(r1))
        # 2324.94 "That combining two functions"
        self.cue(36.64, 37.64, Indicate(VGroup(*r2[0:4]), **hl), Indicate(VGroup(*r3[0:4]), **hl))
        # 2328.06 "multiplying the outputs"
        self.cue(39.76, 40.76, Indicate(VGroup(r1[0], r1[1]), **hl))
        # 2329.62 "of two different functions": key result framed
        self.cue(41.32, 42.32, Create(bbox))

        # ---- Closing (spoken only) ----
        board = VGroup(rows, bbox)
        head2 = title("Closing")
        # 2337.52 "Our main aim today was"
        self.cue(49.22, 50.22, FadeOut(board), FadeOut(head), FadeIn(head2))
        aim = body("Our main aim today: introduce functions", size=F_SECTION).move_to(UP * 1.2)
        lang = body("the language we will be using the rest of the way", color=MUTED).move_to(UP * 0.45)
        nxt = body("Next time: specific calculus contexts", size=F_SECTION).move_to(DOWN * 0.8)
        # 2339.06 "to introduce functions"
        self.cue(50.76, 52.16, Write(aim))
        # 2341.12 "the language that we're going to be using the rest of the way"
        self.cue(52.82, 54.32, Write(lang))
        # 2353.58 "We will deal more with specific calculus contexts"
        self.cue(65.28, 66.78, Write(nxt))
        # 2356.79 "But until next time"
        self.cue(68.49, 68.99, FadeOut(VGroup(aim, lang, nxt)))
        # 2357.50 "until next time, goodbye."
        bye = body("Goodbye.", size=F_MAIN)
        self.cue(69.20, 70.00, Write(bye))

        self.until(DURATION)
