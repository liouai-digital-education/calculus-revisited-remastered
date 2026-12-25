"""
Lecture 3, sequence 6 - Why the notation f^-1: each machine undoes the other; the identity function.
Board 1 (right, bottom): c -f-> 2c-7 -f^-1-> ((2c-7)+7)/2 = c ; d -f^-1-> (d+7)/2 -f-> 2((d+7)/2)-7 = d ;
at the left f^-1 o f = Idnt, f^-1(f(c)) = c, f(f^-1(d)) = d.
Source: work/audio.mp3, [441.40 s, 587.18 s], target duration 145.78 s.
Times below are local: t_local = t_abs - 441.40 (faster-whisper word timestamps, work/timestamps.json).

local  | abs    | spoken cue                                                   | visual action
  0.80 | 442.20 | "as a little aside"                                          | FadeOut the machine of seg05
  5.60 | 447.00 | "such notation as f inverse"                                 | Write f^-1
  8.00 | 449.40 | "f to the minus 1."                                          | Indicate the exponent
 10.42 | 451.82 | "Let's suppose we let a number go into the f machine."       | f^-1 leaves; f-machine at 12.8
 15.70 | 457.10 | "Call that number c."                                        | Write c, arrow
 20.48 | 461.88 | "has, as its output, twice that number minus 7."             | dot crosses f; Write 2c-7
 26.60 | 468.00 | "be the input of the f inverse machine."                     | f^-1-machine, arrow
 33.60 | 475.00 | "It adds 7 onto any input"                                   | Write "Add 7"
 39.10 | 480.50 | "and then divides that result by 2."                         | Write "divide by 2"
 44.00 | 485.40 | "run 2c minus 7 through the f inverse machine"               | dot crosses f^-1
 47.22 | 488.62 | "we have 2c minus 7 plus 7 over 2 equals c."                 | Write ((2c-7)+7)/2, then = c
 56.30 | 497.70 | "the f inverse machine undoes the f machine."                | Indicate f^-1-machine, f-machine
 70.80 | 512.20 | "combine f followed by f inverse"                            | Write f^-1 o f
 80.50 | 521.90 | "what we can call the identity function."                    | Write = identity function
 88.90 | 530.30 | "if the input is c, the output will again be c."             | Indicate c, c
 92.40 | 533.80 | "f inverse of f of c is just c back again."                  | Write f^-1(f(c)) = c
 99.04 | 540.44 | "In a similar way"                                           | chain leaves, results go left
100.90 | 542.30 | "we can reverse these roles."                                | the two machines change places
106.60 | 548.00 | "which order you combine the functions."                     | Indicate the machines in turn
109.00 | 550.40 | "if you run d through the f inverse machine"                 | Write d, arrows; dot crosses f^-1
112.80 | 554.20 | "the output will be d plus 7 over 2."                        | Write (d+7)/2
116.00 | 557.40 | "becomes the input of the f machine"                         | arrow into f
119.46 | 560.86 | "It doubles the input and subtracts 7."                      | Write "Double, subtract 7"; the output
126.00 | 567.40 | "f of f inverse of d gives me d back again."                 | Write f(f^-1(d)) = d ; = d in the chain
135.96 | 577.36 | "f followed by f inverse"                                    | Indicate f^-1 o f = identity function
137.90 | 579.30 | "or f inverse followed by f is ... the identity function"    | Write f o f^-1 = identity function
142.60 | 584.00 | "one is truly the inverse of the other"                      | gold boxes
145.78 | 587.18 | (start of segment 07)                                        | end

Off-board (to report): the machines drawn as boxes (the board only labels its arrows f and f^-1), the
exchange of the two machines, the moving dots, the labels "Add 7, divide by 2" and "Double, subtract 7"
(spoken), f o f^-1 = identity function (spoken; the board has only the other order).
"identity function" is written in full (board: "Idnt").
"""

import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "assets"))
from manim import *
from charte import *

T0 = 441.40         # absolute start of the sequence in audio.mp3
DURATION = 145.78   # 587.18 - 441.40


class Lecture03Seg06(Scene):
    def until(self, t):
        """Attend jusqu'au temps local t (s), cale sur la table des reperes."""
        dt = t - self.renderer.time
        if dt > 1 / 60:
            self.wait(dt)

    def cue(self, start, end, *anims):
        self.until(start)
        self.play(*anims, run_time=end - start)

    def construct(self):
        # ---- Final state of seg05 ----
        prev = final_state(__file__, 5)
        self.add(*prev.mobjects)
        head = prev.head
        self.cue(0.80, 1.30, *[FadeOut(m) for m in others(self, head)])

        # ---- The notation f^-1 ----
        sym = MathTex("f", "^{-1}", font_size=110, color=OBJ2)
        # 447.00 "such notation as f inverse"
        self.cue(5.60, 7.00, Write(sym))
        # 449.40 "f to the minus 1."
        self.cue(8.00, 9.30, Indicate(sym[1], color=BUILD, scale_factor=1.12))
        self.cue(10.42, 10.92, FadeOut(sym))

        # ---- Chains of two machines ----
        y0 = 1.2

        def machine(tex, color):
            name = Tex(tex, "-machine", font_size=F_BODY)
            name[0].set_color(color)
            frame = Rectangle(width=2.55, height=1.15, color=INK, stroke_width=W_CURVE)
            name.move_to(frame)
            return VGroup(frame, name)

        def arrow(color):
            return Arrow(ORIGIN, RIGHT * 0.7, buff=0, color=color, stroke_width=4, tip_length=0.18)

        def chain(start, m1, c1, mid, m2, c2, end, last):
            row = VGroup(formula(start, size=F_MAIN), arrow(c1), m1, arrow(c1), formula(mid, size=F_MAIN),
                         arrow(c2), m2, arrow(c2), formula(end, size=F_MAIN), formula("=", last, size=F_MAIN))
            row.arrange(RIGHT, buff=0.14)
            row[-1].shift(RIGHT * 0.08)
            if row.width > 12.9:
                row.scale(12.9 / row.width)
            return row.move_to(np.array([0, y0, 0]))

        def through(m, color, seconds):
            """Un point entre dans la machine m (il y disparait) et ressort de l'autre cote."""
            l, r = m.get_left()[0] - 0.1, m.get_right()[0] + 0.1
            stops = (0, 0.12, 0.42, 0.47, 0.53, 0.58, 0.88, 1)
            xs = (l - 0.6, l - 0.6, l, l, r, r, r + 0.55, r + 0.55)
            alphas = (0, 1, 1, 0, 0, 1, 1, 0)

            def step(d, t):
                d.move_to(np.array([np.interp(t, stops, xs), y0, 0])).set_opacity(np.interp(t, stops, alphas))

            return UpdateFromAlphaFunc(Dot(radius=0.09, color=color).set_opacity(0), step,
                                       run_time=seconds, rate_func=linear)

        c, a1, mf, a2, mid, a3, mg, a4, end, eqc = ch = chain(
            "c", machine("$f$", OBJ1), OBJ1, "2c-7", machine("$f^{-1}$", OBJ2), OBJ2,
            r"\frac{(2c-7)+7}{2}", "c")

        # 454.20 "go into the f machine."
        self.cue(12.80, 14.30, Create(mf[0]), Write(mf[1]))
        # 457.10 "Call that number c."
        self.cue(16.00, 17.30, Write(c), GrowArrow(a1))
        # 461.88 "has, as its output, twice that number minus 7."
        self.until(20.30)
        self.play(through(mf, OBJ1, 2.6), GrowArrow(a2, run_time=0.8), Succession(Wait(1.6), Write(mid, run_time=2.2)))
        # 468.00 "be the input of the f inverse machine."
        self.cue(26.60, 28.60, GrowArrow(a3), Create(mg[0]), Write(mg[1]))
        # 475.00 "It adds 7 onto any input and then divides that result by 2."
        does_g = Tex("Add 7,", " divide by 2", font_size=F_BODY).next_to(mg, DOWN, buff=0.3)
        self.cue(33.60, 34.90, Write(does_g[0]))
        self.cue(39.10, 40.90, Write(does_g[1]))
        # 485.40 "run 2c minus 7 through the f inverse machine"
        self.until(44.00)
        self.play(through(mg, OBJ2, 2.8), GrowArrow(a4, run_time=0.8))
        # 488.62 "we have 2c minus 7 plus 7 over 2"
        self.cue(47.22, 52.00, Write(end))
        # 494.10 "equals c."
        self.cue(52.70, 54.20, Write(eqc))
        # 497.70 "the f inverse machine undoes the f machine."
        self.cue(56.80, 60.80, LaggedStart(Indicate(mg, color=OBJ2, scale_factor=1.07),
                                           Indicate(mf, color=OBJ1, scale_factor=1.07), lag_ratio=0.8))

        # ---- f^-1 o f is the identity ----
        def composed(outer, inner, x):
            m = formula(outer, r"\circ", inner, "=", r"\text{identity function}", size=F_MAIN)
            v = "c" if inner == "f" else "d"
            n = formula(outer, "(", inner, f"({v})", ")", "=", v, size=F_MAIN)
            for k in (m, n):
                k[0].set_color(OBJ2 if outer != "f" else OBJ1)
                k[2].set_color(OBJ1 if inner == "f" else OBJ2)
            m.move_to(np.array([x, -1.35, 0]))
            n.move_to(np.array([x, -2.35, 0]))
            return m, n

        id1, el1 = composed("f^{-1}", "f", 0)
        # 512.20 "combine f followed by f inverse, f inverse following f"
        self.cue(70.80, 72.00, Indicate(mf, color=OBJ1, scale_factor=1.07))
        self.cue(74.80, 76.00, Indicate(mg, color=OBJ2, scale_factor=1.07))
        self.cue(76.46, 79.00, Write(id1[:3]))
        # 521.90 "what we can call the identity function."
        self.cue(80.50, 83.60, Write(id1[3:]))
        # 530.30 "if the input is c, the output will again be c."
        self.cue(88.40, 89.60, Indicate(c, color=BUILD, scale_factor=1.35))
        self.cue(90.60, 91.60, Indicate(eqc[1], color=BUILD, scale_factor=1.35))
        # 533.80 "f inverse of f of c is just c back again."
        self.cue(92.40, 95.40, Write(el1[:5]))
        self.cue(96.40, 98.30, Write(el1[5:]))

        # ---- The other order ----
        ch2 = chain("d", machine("$f^{-1}$", OBJ2), OBJ2, r"\frac{d+7}{2}", machine("$f$", OBJ1), OBJ1,
                    r"2\left(\frac{d+7}{2}\right)-7", "d")
        d, b1, ng, b2, mid2, b3, nf, b4, end2, eqd = ch2
        # 540.44 "In a similar way"
        self.cue(99.04, 100.00, *[FadeOut(m) for m in (c, a1, a2, mid, a3, a4, end, eqc, does_g)],
                 id1.animate.set_x(-3.1), el1.animate.set_x(-3.1))
        # 542.30 "we can reverse these roles."
        self.cue(100.90, 102.70, Transform(mf, nf, path_arc=PI / 2), Transform(mg, ng, path_arc=PI / 2))
        # 548.00 "which order you combine the functions."
        self.cue(105.50, 107.70, LaggedStart(Indicate(mg, color=OBJ2, scale_factor=1.07),
                                             Indicate(mf, color=OBJ1, scale_factor=1.07), lag_ratio=0.6))
        # 550.40 "if you run d through the f inverse machine"
        self.cue(108.80, 109.90, Write(d), GrowArrow(b1))
        self.until(110.00)
        self.play(through(ng, OBJ2, 2.6), GrowArrow(b2, run_time=0.8))
        # 554.20 "the output will be d plus 7 over 2."
        self.cue(112.80, 114.70, Write(mid2))
        # 557.40 "becomes the input of the f machine"
        self.cue(115.90, 117.10, GrowArrow(b3))
        # 560.86 "It doubles the input and subtracts 7."
        does_f = Tex("Double,", " subtract 7", font_size=F_BODY).next_to(nf, DOWN, buff=0.3)
        self.cue(119.46, 120.70, Write(does_f[0]))
        self.cue(121.00, 122.10, Write(does_f[1]))
        self.until(122.20)
        self.play(through(nf, OBJ1, 2.0), GrowArrow(b4, run_time=0.6), Succession(Wait(1.1), Write(end2, run_time=2.2)))
        # 567.40 "f of f inverse of d gives me d back again."
        id2, el2 = composed("f", "f^{-1}", 3.1)
        self.cue(126.00, 129.30, Write(el2[:5]))
        self.cue(130.20, 132.20, Write(el2[5:]), Write(eqd))
        # 577.36 "f followed by f inverse"
        self.cue(135.80, 137.20, Indicate(id1, color=None, scale_factor=1.08))
        # 579.30 "or f inverse followed by f is what we call the identity function"
        self.cue(137.60, 139.10, Write(id2[:3]))
        self.cue(139.40, 141.20, Write(id2[3:]))
        # 584.00 "one is truly the inverse of the other"
        self.cue(142.60, 143.80, Create(boxed(id1)), Create(boxed(id2)))

        self.head = head
        self.keep = SimpleNamespace()
        self.until(DURATION)
