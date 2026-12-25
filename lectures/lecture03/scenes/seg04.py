"""
Lecture 3, sequence 4 - Generalization y = f(x) <=> x = f^-1(y); example y = 2x-7, solved for x.
Board 1 (right, top): y = f(x) ; x = f^-1(y).  "Example": -> y = 2x-7 ; y = f(x) = 2x-7, and below
x = (y+7)/2 ; x = f^-1(y) = (y+7)/2, with a vertical double arrow between the two left-hand equations.
Source: work/audio.mp3, [268.24 s, 352.48 s], target duration 84.24 s.
Times below are local: t_local = t_abs - 268.24 (faster-whisper word timestamps, work/timestamps.json).

local  | abs    | spoken cue                                                   | visual action
  0.30 | 268.54 | "To generalize this result"                                  | FadeOut the content of seg03
  4.60 | 272.84 | "If y equals f of x"                                         | Write y = f(x)
  8.00 | 276.24 | "where y is being emphasized"                                | y turns orange + zoom
 11.80 | 280.04 | "if we wish to switch the emphasis"                          | Indicate subtitle
 14.60 | 282.84 | "then we write x equals f inverse of y."                     | Write <=> x = f^-1(y)
 19.40 | 287.64 | "This is read f inverse of y"                                | Indicate f^-1(y)
 23.26 | 291.50 | "inverts the roles of x and y."                              | Indicate x and y; gold box
 27.00 | 295.24 | "in terms of a particular example."                          | statement moves up; subtitle leaves
 32.20 | 300.44 | "y equals 2x minus 7"                                        | Write y = 2x-7
 38.06 | 306.30 | "y equals f of x, where f of x is 2x minus 7."               | Write y = f(x) = 2x-7
 55.16 | 323.40 | "solve for x in terms of y."                                 | Write "Solve for x in terms of y"
 60.90 | 329.14 | "if we solve for x in terms of y"                            | Write x = (y+7)/2
 66.00 | 334.24 | "x is being emphasized."                                     | x turns orange + zoom
 68.30 | 336.54 | "These two statements tell us the same thing"                | label leaves, vertical <=> appears
 72.00 | 340.24 | "x equals f inverse of y"                                    | Write x = f^-1(y)
 74.40 | 342.64 | "and f inverse of y is just y plus 7 over 2."                | Write = (y+7)/2
 79.50 | 347.74 | "the connection between f inverse and f"                     | Indicate f^-1, then f
 82.20 | 350.44 | "how one undoes the other."                                  | Indicate 2x-7 and (y+7)/2
 84.24 | 352.48 | (start of segment 05)                                        | end

Off-board (to report): only the words "Solve for x in terms of y" (spoken). The steps of the solution
are neither spoken nor written, so they are not shown. The board's ";" in the general statement is <=>.
"""

import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "assets"))
from manim import *
from charte import *

T0 = 268.24        # absolute start of the sequence in audio.mp3
DURATION = 84.24   # 352.48 - 268.24


class Lecture03Seg04(Scene):
    def until(self, t):
        """Attend jusqu'au temps local t (s), cale sur la table des reperes."""
        dt = t - self.renderer.time
        if dt > 1 / 60:
            self.wait(dt)

    def cue(self, start, end, *anims):
        self.until(start)
        self.play(*anims, run_time=end - start)

    def emphasize(self, start, end, m):
        """Zoom leger ; la variable reste orange."""
        self.cue(start, start + 0.3, m.animate.set_color(BUILD))
        self.cue(start + 0.3, end, Indicate(m, color=BUILD, scale_factor=1.3))

    def construct(self):
        # ---- Final state of seg03 ----
        prev = final_state(__file__, 3)
        self.add(*prev.mobjects)
        head, sub = prev.head, prev.keep.sub
        self.cue(0.30, 0.80, *[FadeOut(m) for m in others(self, head, sub)])

        def at(m, x, y):
            """Centre en x, signe = (le premier) a la hauteur y."""
            m.set_x(x)
            return m.shift(UP * (y - m.get_part_by_tex("=").get_y()))

        # ---- General statement ----
        big = 60
        gen = at(formula("y", "=", "f", "(", "x", ")", size=big), -2.7, 0.2)
        inv = at(formula("x", "=", "f^{-1}", "(", "y", ")", size=big), 2.7, 0.2)
        eqv = formula(r"\Longleftrightarrow", size=big).move_to(np.array([0, 0.2, 0]))
        gen.shift(RIGHT * (eqv.get_left()[0] - 0.7 - gen.get_right()[0]))
        inv.shift(RIGHT * (eqv.get_right()[0] + 0.7 - inv.get_left()[0]))
        VGroup(gen, eqv, inv).set_x(0)
        gen[2].set_color(OBJ1)
        inv[2].set_color(OBJ2)
        # 272.84 "If y equals f of x"
        self.cue(4.60, 6.50, Write(gen))
        # 276.24 "where y is being emphasized"
        self.emphasize(8.00, 9.60, gen[0])
        # 280.04 "if we wish to switch the emphasis"
        self.cue(11.80, 13.30, Indicate(sub, color=INK, scale_factor=1.12))
        # 282.84 "then we write x equals f inverse of y."
        self.cue(14.60, 18.40, LaggedStart(Write(eqv, run_time=1.0), Write(inv, run_time=2.6), lag_ratio=0.9))
        # 287.64 "This is read f inverse of y"
        self.cue(19.40, 20.80, Indicate(inv[2:], color=OBJ2, scale_factor=1.12))
        # 291.50 "inverts the roles of x and y."
        self.cue(23.26, 24.86, LaggedStart(
            AnimationGroup(Indicate(gen[0], color=BUILD, scale_factor=1.25),
                           Succession(inv[0].animate(run_time=0.3).set_color(BUILD),
                                      Indicate(inv[0], color=BUILD, scale_factor=1.25, run_time=0.7))),
            AnimationGroup(Indicate(gen[4], color=INK, scale_factor=1.25),
                           Indicate(inv[4], color=INK, scale_factor=1.25)), lag_ratio=0.5))
        statement = VGroup(gen, eqv, inv)
        box = boxed(statement)
        self.cue(24.95, 25.75, Create(box))

        # ---- Example ----
        # 295.24 "in terms of a particular example."
        whole = VGroup(statement, box)
        self.cue(27.00, 28.20, FadeOut(sub, run_time=0.5), whole.animate.scale(0.73).move_to(np.array([0, 2.15, 0])))
        yt, yb, xl, xr = 0.65, -1.95, -3.0, 2.7
        e1 = at(formula("y", "=", "2x-7", size=F_MAIN), xl, yt)
        e2 = at(formula("y", "=", "f", "(x)", "=", "2x-7", size=F_MAIN), xr, yt)
        e3 = at(formula("x", "=", r"\frac{y+7}{2}", size=F_MAIN), xl, yb)
        e4 = at(formula("x", "=", "f^{-1}", "(y)", "=", r"\frac{y+7}{2}", size=F_MAIN), xr, yb)
        e2[2].set_color(OBJ1)
        e4[2].set_color(OBJ2)
        for m in (e2, e3, e4):   # colonnes alignees a gauche
            m.align_to(e1 if m is e3 else e4, LEFT)
        # 300.44 "y equals 2x minus 7"
        self.cue(32.20, 34.60, Write(e1))
        # 306.30 "y equals f of x, where f of x is 2x minus 7."
        self.cue(38.06, 39.36, Write(e2[:4]))
        self.cue(40.00, 41.70, Write(e2[4:]))
        # 323.40 "solve for x in terms of y."
        solve = body("Solve for $x$ in terms of $y$").move_to(np.array([0, (yt + yb) / 2, 0]))
        solve.align_to(e1, LEFT)
        self.cue(55.16, 57.36, Write(solve))
        # 329.14 "if we solve for x in terms of y"
        self.cue(60.90, 63.60, Write(e3))
        # 334.24 "x is being emphasized."
        self.emphasize(66.00, 67.60, e3[0])
        # 336.54 "These two statements tell us the same thing"
        updown = formula(r"\Longleftrightarrow", size=F_MAIN).rotate(PI / 2)
        updown.move_to(np.array([e1.get_x(), (yt + yb) / 2 + 0.12, 0]))
        self.cue(68.30, 68.70, FadeOut(solve))
        self.cue(68.75, 69.65, FadeIn(updown))
        # 340.24 "x equals f inverse of y"
        self.cue(72.00, 73.70, Write(e4[:4]))
        # 342.64 "and f inverse of y is just y plus 7 over 2."
        self.cue(74.40, 77.40, Write(e4[4:]))
        # 347.74 "the connection between f inverse and f"
        self.cue(79.50, 81.90, LaggedStart(Indicate(e4[2], color=OBJ2, scale_factor=1.2),
                                           Indicate(e2[2], color=OBJ1, scale_factor=1.2), lag_ratio=0.6))
        # 350.44 "how one undoes the other."
        self.cue(82.20, 83.80, LaggedStart(Indicate(e2[5], color=OBJ1, scale_factor=1.12),
                                           Indicate(e4[5], color=OBJ2, scale_factor=1.12), lag_ratio=0.4))

        self.head = head
        self.keep = SimpleNamespace()
        self.until(DURATION)
