"""
Lecture 3, sequence 3 - The same idea further on: exponents/logarithms, sine/inverse sine;
independent versus dependent variable.
Board 1 (left): y = log_b x ; b^y = x   and   y = sin^-1 x ; x = sin y, with the emphasized variable
double-underlined (y, then x, in each pair).
Source: work/audio.mp3, [167.82 s, 268.24 s], target duration 100.42 s.
Times below are local: t_local = t_abs - 167.82 (faster-whisper word timestamps, work/timestamps.json).

local  | abs    | spoken cue                                                   | visual action
  0.30 | 168.12 | "this idea goes with us."                                    | FadeOut the content of seg02
  3.10 | 170.92 | "multiplication and division are inverses of one another."   | Write Multiplication <-> Division
 10.20 | 178.02 | "we find additional examples of this."                       | FadeOut
 15.40 | 183.22 | "knows how to use exponents"                                 | Write "Exponents"
 18.20 | 186.02 | "how to study logarithms."                                   | Write <-> "Logarithms"
 20.90 | 188.72 | "if y equals the log of x to the base b"                     | Write y = log_b x
 23.95 | 191.77 | "this is a synonym for saying"                               | Write <=>
 25.60 | 193.42 | "that b to the y equals x."                                  | Write b^y = x
 36.30 | 204.12 | "the number y is being emphasized"                           | y turns orange + zoom
 39.60 | 207.42 | "it's the number x that's being emphasized."                 | x turns orange + zoom
 47.00 | 214.82 | "which of the two forms we use"                              | zoom on each form
 54.20 | 222.02 | "if we know one of these two"                                | Indicate b^y = x
 57.40 | 225.22 | "study the other"                                            | Indicate y = log_b x
 61.00 | 228.82 | "This, of course, continues"                                 | FadeOut
 65.30 | 233.12 | "the so-called inverse trigonometric functions."             | Write "Inverse trigonometric functions"
 67.95 | 235.77 | "If y equals the inverse sine of x"                          | Write y = sin^-1 x
 70.40 | 238.22 | "that's the same thing as saying"                            | Write <=>
 72.10 | 239.92 | "x equals sine y."                                           | Write x = sin y
 77.80 | 245.62 | "y is being emphasized."                                     | y turns orange + zoom
 80.90 | 248.72 | "it's x that's being emphasized."                            | x turns orange + zoom
 91.60 | 259.42 | "x is the independent variable, y the dependent variable."   | Write both labels under y = sin^-1 x
 96.30 | 264.12 | "y is the independent variable, x the dependent variable."   | Write both labels under x = sin y
100.42 | 268.24 | (start of segment 04)                                        | end

Spoken only (to report): multiplication/division, the words exponents, logarithms, inverse trigonometric
functions, and the independent/dependent labels. The board's double underlining is replaced by a
colour and a light zoom; the board's ";" by <=>.
"""

import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "assets"))
from manim import *
from charte import *

T0 = 167.82         # absolute start of the sequence in audio.mp3
DURATION = 100.42   # 268.24 - 167.82


class Lecture03Seg03(Scene):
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
        # ---- Final state of seg02 ----
        prev = final_state(__file__, 2)
        self.add(*prev.mobjects)
        head, sub = prev.head, prev.keep.sub
        self.cue(0.30, 0.80, *[FadeOut(m) for m in others(self, head, sub)])

        def words(left, right, y):
            """left <-> right, sur une meme ligne de base."""
            g = VGroup(body(left, size=F_MAIN), formula(r"\longleftrightarrow", color=MUTED, size=F_MAIN),
                       body(right, size=F_MAIN)).arrange(RIGHT, buff=0.5)
            g[2].shift(UP * (g[0][0][0].get_bottom()[1] - g[2][0][0].get_bottom()[1]))
            return g.shift(np.array([0, y, 0]) - g[1].get_center())

        # 170.92 "multiplication and division are inverses of one another."
        md = words("Multiplication", "Division", 0.3)
        self.cue(3.10, 5.40, LaggedStart(Write(md[0]), Write(md[2]), FadeIn(md[1]), lag_ratio=0.5))
        # 178.02 "we find additional examples of this."
        self.cue(10.20, 10.70, FadeOut(md))

        # ---- Exponents and logarithms ----
        big, y0 = 60, 0.0
        el = words("Logarithms", "Exponents", 1.45)   # chaque mot au-dessus de sa formule
        el[0].set_x(-3.0)
        el[2].set_x(3.0)
        # 183.22 "knows how to use exponents"
        self.cue(15.40, 16.50, Write(el[2]))
        # 186.02 "how to study logarithms."
        self.cue(18.20, 19.80, FadeIn(el[1]), Write(el[0]))

        def pair(left, right):
            """left <=> right, signes = alignes ; <=> au centre."""
            mid = formula(r"\Longleftrightarrow", size=big).move_to(np.array([0, y0, 0]))
            a, b = formula(*left, size=big), formula(*right, size=big)
            for m, x in ((a, -3.0), (b, 3.0)):
                m.set_x(x)
                m.shift(UP * (y0 - m.get_part_by_tex("=").get_y()))
            return a, mid, b

        lg, syn, ex = pair(("y", "=", r"\log_b", "x"), ("b", "^y", "=", "x"))
        # 188.72 "if y equals the log of x to the base b"
        self.cue(20.90, 23.40, Write(lg))
        # 191.77 "this is a synonym for saying"
        self.cue(23.95, 24.95, Write(syn))
        # 193.42 "that b to the y equals x."
        self.cue(25.60, 28.00, Write(ex))
        # 204.12 "the number y is being emphasized"
        self.emphasize(36.30, 37.90, lg[0])
        # 207.42 "it's the number x that's being emphasized."
        self.emphasize(39.60, 41.20, ex[3])
        # 214.82 "which of the two forms we use"
        self.cue(47.00, 49.20, LaggedStart(Indicate(lg, color=None, scale_factor=1.1),
                                           Indicate(ex, color=None, scale_factor=1.1), lag_ratio=0.6))
        # 222.02 "if we know one of these two" ; 225.22 "study the other"
        self.cue(54.20, 55.60, Indicate(ex, color=None, scale_factor=1.1))
        self.cue(57.40, 58.80, Indicate(lg, color=None, scale_factor=1.1))
        # 228.82 "This, of course, continues"
        self.cue(61.00, 61.50, *[FadeOut(m) for m in others(self, head, sub)])

        # ---- Sine and inverse sine ----
        it = body("Inverse trigonometric functions", size=F_MAIN).move_to(np.array([0, 1.45, 0]))
        # 233.12 "the so-called inverse trigonometric functions."
        self.cue(65.30, 67.40, Write(it))
        asin, eqv, sine = pair(("y", "=", r"\sin^{-1}", "x"), ("x", "=", r"\sin", "y"))
        # 235.77 "If y equals the inverse sine of x"
        self.cue(67.95, 69.95, Write(asin))
        # 238.22 "that's the same thing as saying"
        self.cue(70.40, 71.40, Write(eqv))
        # 239.92 "x equals sine y."
        self.cue(72.10, 73.70, Write(sine))
        # 245.62 "y is being emphasized."
        self.emphasize(77.80, 79.40, asin[0])
        # 248.72 "it's x that's being emphasized."
        self.emphasize(80.90, 82.50, sine[0])

        # ---- Independent versus dependent variable ----
        def roles(ind, dep, m):
            a = Tex(f"${ind}$", ": independent variable", font_size=F_BODY)
            b = Tex(f"${dep}$", ": dependent variable", font_size=F_BODY)
            b[0].set_color(BUILD)
            VGroup(a, b).arrange(DOWN, buff=0.35, aligned_edge=LEFT)
            return VGroup(a, b).move_to(np.array([m.get_x(), -1.65, 0]))

        r1, r2 = roles("x", "y", asin), roles("y", "x", sine)
        # 259.42 "x is the independent variable, y the dependent variable."
        self.cue(91.60, 92.90, Write(r1[0]))
        self.cue(93.10, 94.60, Write(r1[1]))
        # 264.12 "y is the independent variable, x the dependent variable."
        self.cue(96.30, 98.10, Write(r2[0]))
        self.cue(98.60, 100.00, Write(r2[1]))

        self.head = head
        self.keep = SimpleNamespace(sub=sub)
        self.until(DURATION)
