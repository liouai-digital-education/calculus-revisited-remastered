"""
Lecture 2, sequence 27 - Order matters: p = f o g versus q = g o f.
Board 6 = bottom-right photo of work/boards/board3-1.png:
  LEFT, bottom : "a+b = b+a" ; "a:b != b:a"  (written with the division sign)
  RIGHT, top   : "p = f o g" ; box diagram  x -> [ [g] -x+1-> [f] ] -> 2(x+1)  (outer box) ;
                 "p(x) = 2(x+1) = 2x+2" ; "q(x) = 2x+1"
  (The brace f(x)g(x)=2x(x+1), f o g(x)=2x+2, g o f(x)=2x+1 belongs to segment 21.)
Source: work/audio.mp3, [2180.18 s, 2288.30 s], target duration 108.12 s.
Times below are local: t_local = t_abs - 2180.18 (faster-whisper word timestamps, work/timestamps.json).

Colours: f = blue (OBJ1), g = green (OBJ2), q = orange (BUILD), p = white (INK).

local  | abs      | spoken cue                                                    | visual action
  0.00 | 2180.18  | "Now this type of function combination called composition"    | Indicate q = g o f
  5.84 | 2186.02  | "It depends on the order"                                     | Indicate g and f in g o f
 10.48 | 2190.66  | "For example"                                                 | FadeOut dom q = dom f + wavy line
 11.68 | 2191.86  | "when you add two numbers a and b"                            | Write a+b
 14.06 | 2194.24  | "in which order you add them"                                 | Write = b+a
 16.84 | 2197.02  | "when you divide two numbers a and b"                         | Write a:b
 19.28 | 2199.46  | "the quotient does depend on the order"                       | Write != b:a
 22.80 | 2202.98  | "the same thing is true here"                                 | Indicate g o f
 24.58 | 2204.76  | "Let's call p the function"                                   | Write p = f o g
 27.54 | 2207.72  | "which starts with the g machine"                             | Indicate g
 29.32 | 2209.50  | "followed by the f machine"                                   | Indicate f
 34.02 | 2214.20  | "making this circle look like an O"                           | Indicate the circle
 37.64 | 2217.82  | "a little bit like fog"                                       | Indicate f o g
 47.40 | 2227.58  | "start with the g machine first"                              | Create g box
 50.34 | 2230.52  | "then the f machine"                                          | Create f box
 53.96 | 2234.14  | "If the input is x"                                           | input arrow + x
 56.12 | 2236.30  | "the output of the g machine is one more than the input"      | Indicate g(x)=x+1
 59.98 | 2240.16  | "make the input x plus 1 to the f machine"                    | middle arrow + x+1
 62.92 | 2243.10  | "What does f do?"                                             | Indicate f box
 65.60 | 2245.78  | "Remember, f doubles"                                         | Indicate f(x)=2x
 69.30 | 2249.48  | "the input"                                                   | Indicate x+1
 71.14 | 2251.32  | "So the output here would be what?"                           | output arrow
 72.62 | 2252.80  | "Twice x plus 1"                                              | Write 2(x+1)
 76.04 | 2256.22  | "what would p of x look like?"                                | Write p(x) =
 78.44 | 2258.62  | "If x goes into the p machine"                                | Create outer box ; Write "p-machine"
 83.08 | 2263.26  | "is twice x plus 1"                                           | Write 2(x+1)
 85.40 | 2265.58  | "or 2x plus 2"                                                | Write = 2x+2
 88.94 | 2269.12  | "when we put the f and the g machine in the other order"      | Indicate the q-machine (left)
 91.56 | 2271.74  | "and form q of x"                                             | Write q(x) =
 95.60 | 2275.78  | "Let's go back here and look"                                 | Indicate q(x)=2x+1 (left)
 97.52 | 2277.70  | "The output was 2x plus 1"                                    | Indicate 2x+1 (left) ; Write 2x+1 (right)
102.74 | 2282.92  | "a different function machine"                                | Indicate p-machine and q-machine
104.28 | 2284.46  | "by interchanging the f and the g"                            | Indicate f o g and g o f
106.54 | 2286.72  | "And the answer is yes"                                       | Write p != q ; gold frame
108.12 | 2288.30  | (start of segment 21: "In other words, what I'd like you...") | end

Off-board (to report): the label "p-machine" above the outer box (spoken "the p machine"), the
"p != q" and its gold frame (spoken "do you build a different function machine ... yes"), the colours.
The board's boxes on the right are labelled only "g" and "f"; this is kept.

Revised after review (2026-12-24); this overrides the table above:
- the seg19 board is erased at 10.5; the arithmetic analogy, then the p-machine, are alone and centred;
- f(x)=2x, g(x)=x+1 come back at 44.4 as a reminder; q = g o f is written next to p = f o g at 88.9
  (instead of pointing back at the q-machine).
"""

import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "assets"))
from manim import *
from charte import *

T0 = 2180.18       # absolute start of the sequence in audio.mp3
DURATION = 108.12  # 2288.30 - 2180.18


def flow(start, end, color=INK):
    """Fleche droite d'un schema de machines (sans marge)."""
    return Arrow(start, end, color=color, stroke_width=3, buff=0, tip_length=0.18,
                 max_tip_length_to_length_ratio=0.3)


def machine(name, color, center, width=1.6, height=0.85, size=F_LABEL):
    box = Rectangle(width=width, height=height, color=color, stroke_width=3).move_to(center)
    lab = Tex(name, font_size=size, color=color).move_to(center)
    return VGroup(box, lab)


class Lecture02Seg20(Scene):
    def until(self, t):
        """Attend jusqu'au temps local t (s), cale sur la table des reperes."""
        dt = t - self.renderer.time
        if dt > 1 / 60:
            self.wait(dt)

    def cue(self, start, end, *anims):
        self.until(start)
        self.play(*anims, run_time=end - start)

    def construct(self):
        prev = final_state(__file__, 19)
        self.add(*prev.mobjects)
        head, ql = prev.head, prev.keep.ql

        hl = dict(color=BUILD, scale_factor=1.08)
        hb = dict(color=GOLD_T, scale_factor=1.05)   # pour les objets orange (q)
        XR = 0.0                                       # tout est centre

        # 2180.18 "Now this type of function combination called composition"
        self.cue(0.00, 1.00, Indicate(VGroup(*ql[0:5]), **hb))
        # 2186.02 "It depends on the order"
        self.cue(5.84, 6.84, Indicate(ql[2], **hl), Indicate(ql[4], **hl))

        # ---- Arithmetic analogy (board 6, left bottom), alone and centred ----
        # 2190.66 "For example"
        self.cue(10.48, 10.98, *[FadeOut(m) for m in others(self, head)])
        ab = formula("a+b", "=", "b+a", size=F_MAIN)
        ad = formula(r"a\div b", r"\neq", r"b\div a", size=F_MAIN)
        ab.move_to(np.array([0, 0.6, 0]))
        ad.move_to(np.array([0, -0.4, 0]))
        ad.shift(RIGHT * (ab[1].get_center()[0] - ad[1].get_center()[0]))
        # 2191.86 "add two numbers a and b" / 2194.24 "in which order you add them"
        self.cue(11.68, 12.88, Write(ab[0]))
        self.cue(14.06, 15.26, Write(VGroup(ab[1], ab[2])))
        # 2197.02 "divide two numbers a and b" / 2199.46 "the quotient does depend on the order"
        self.cue(16.84, 18.04, Write(ad[0]))
        self.cue(19.28, 20.68, Write(VGroup(ad[1], ad[2])))
        # 2202.98 "the same thing is true here"
        self.cue(22.80, 23.80, Indicate(ad, **hl))
        self.cue(23.90, 24.40, FadeOut(VGroup(ab, ad)))

        # ---- p = f o g (board 6, right), centred ----
        pl = formula("p", "=", "f", r"\circ", "g", size=F_MAIN)
        pl[2].set_color(OBJ1); pl[4].set_color(OBJ2)
        pl.move_to(np.array([XR, 0.35, 0]))
        # 2204.76 "Let's call p the function"
        self.cue(24.58, 25.88, Write(pl))
        # 2207.72 "which starts with the g machine" / 2209.50 "followed by the f machine"
        self.cue(27.54, 28.54, Indicate(pl[4], **hl))
        self.cue(29.32, 30.32, Indicate(pl[2], **hl))
        # 2214.20 "making this circle look like an O"
        self.cue(34.02, 35.02, Indicate(pl[3], color=BUILD, scale_factor=1.6))
        # 2217.82 "a little bit like fog"
        self.cue(37.64, 38.64, Indicate(VGroup(*pl[2:5]), **hl))

        fg = formula("f(x)", "=", "2x", r",\quad", "g(x)", "=", "x+1").move_to(np.array([XR, -0.45, 0]))
        fg[0].set_color(OBJ1); fg[4].set_color(OBJ2)
        # 2224.58 "what are we going to do here now?": reminder of the two machines
        self.cue(44.40, 45.40, FadeIn(fg))

        # Machine diagram, mirror of the q-machine (board: boxes labelled "g" and "f")
        Y = 1.65
        gm2 = machine("$g$", OBJ2, np.array([-1.9, Y, 0]), width=2.0, size=F_MAIN)
        fm2 = machine("$f$", OBJ1, np.array([1.9, Y, 0]), width=2.0, size=F_MAIN)
        b_in = flow(np.array([-5.0, Y, 0]), gm2[0].get_left())
        b_mid = flow(gm2[0].get_right(), fm2[0].get_left())
        b_out = flow(fm2[0].get_right(), np.array([5.0, Y, 0]))
        m_in = formula("x").next_to(b_in, UP, buff=0.12).shift(LEFT * 0.2)
        m_mid = formula("x+1").next_to(b_mid, UP, buff=0.12)
        m_out = formula("2(x+1)").next_to(b_out, UP, buff=0.12).shift(RIGHT * 0.05)
        outer2 = SurroundingRectangle(VGroup(gm2, fm2), color=INK, stroke_width=W_FRAME, buff=0.2)
        l_p = Tex(r"$p$-machine", font_size=F_LABEL, color=INK).next_to(outer2, UP, buff=0.12)

        # 2227.58 "start with the g machine first" / 2230.52 "then the f machine"
        self.cue(47.40, 48.60, Create(gm2[0]), Write(gm2[1]))
        self.cue(50.34, 51.44, Create(fm2[0]), Write(fm2[1]))
        # 2234.14 "If the input is x"
        self.cue(53.96, 54.96, GrowArrow(b_in), Write(m_in))
        # 2236.30 "the output of the g machine is one more than the input"
        self.cue(56.12, 57.12, Indicate(VGroup(*fg[4:7]), **hl), Indicate(gm2, **hl))
        # 2240.16 "make the input x plus 1 to the f machine"
        self.cue(59.98, 61.18, GrowArrow(b_mid), Write(m_mid))
        # 2243.10 "What does f do?" / 2245.78 "Remember, f doubles" / 2249.48 "the input"
        self.cue(62.92, 63.92, Indicate(fm2, **hl))
        self.cue(65.60, 66.60, Indicate(VGroup(*fg[0:3]), **hl))
        self.cue(69.30, 70.30, Indicate(m_mid, **hl))
        # 2251.32 "So the output here would be what?" / 2252.80 "Twice x plus 1"
        self.cue(71.14, 72.04, GrowArrow(b_out))
        self.cue(72.62, 73.92, Write(m_out))

        # ---- p(x) and q(x) ----
        px = formula("p(x)", "=", "2(x+1)", "=", "2x+2", size=F_MAIN)
        qx2 = formula("q(x)", "=", "2x+1", size=F_MAIN)
        qx2[0].set_color(BUILD)
        neq = formula("p", r"\neq", "q", size=F_MAIN)
        neq[2].set_color(BUILD)
        px.move_to(np.array([0, -1.45, 0]))
        qx2.move_to(np.array([0, -2.15, 0]))
        qx2.shift(RIGHT * (px[1].get_left()[0] - qx2[1].get_left()[0]))
        neq.move_to(qx2).align_to(px, RIGHT)
        block = VGroup(px, qx2, neq)
        block.shift(RIGHT * (XR - block.get_center()[0]))
        pbox = boxed(block)

        # 2256.22 "what would p of x look like?"
        self.cue(76.04, 77.24, Write(VGroup(px[0], px[1])))
        # 2258.62 "If x goes into the p machine"
        self.cue(78.44, 79.84, Create(outer2))
        self.cue(79.90, 80.90, Write(l_p))
        # 2263.26 "is twice x plus 1" / 2265.58 "or 2x plus 2"
        self.cue(83.08, 84.48, Write(px[2]), Indicate(m_out, **hl))
        self.cue(85.40, 86.80, Write(VGroup(px[3], px[4])))

        # 2269.12 "when we put the f and the g machine in the other order"
        ql2 = formula("q", "=", "g", r"\circ", "f", size=F_MAIN)
        ql2[0].set_color(BUILD); ql2[2].set_color(OBJ2); ql2[4].set_color(OBJ1)
        pair = VGroup(pl.copy(), ql2).arrange(RIGHT, buff=1.4).move_to(pl)
        self.cue(88.94, 90.14, pl.animate.move_to(pair[0]), Write(ql2))
        # 2271.74 "and form q of x"
        self.cue(91.56, 92.56, Write(VGroup(qx2[0], qx2[1])))
        # 2275.78 "Let's go back here and look"
        self.cue(95.60, 96.60, Indicate(ql2, **hb))
        # 2277.70 "The output was 2x plus 1"
        self.cue(97.52, 98.72, Write(qx2[2]))
        # 2282.92 "a different function machine"
        self.cue(102.74, 103.74, Indicate(VGroup(outer2, l_p), **hb))
        # 2284.46 "by interchanging the f and the g"
        self.cue(104.28, 105.48, Indicate(VGroup(*pl[2:5]), **hl), Indicate(VGroup(*ql2[2:5]), **hl))
        # 2286.72 "And the answer is yes"
        self.cue(106.54, 107.34, Write(neq))
        self.cue(107.36, 108.06, Create(pbox))

        self.head = head
        self.until(DURATION)
