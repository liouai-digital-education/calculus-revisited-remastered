"""
Lecture 2, sequence 26 - Composition q = g o f as chained machines.
Board 6 = bottom-right photo of work/boards/board3-1.png, LEFT half:
  "Composition of functions" ; box diagram  x -> [ [f-machine] -2x-> [g-machine] ] -> 2x+1
  (both machines inside an outer box) ; "q = g o f -> q(x) = g(f(x))" (g(f(x)) underlined) ;
  "f(x)=2x, g(x)=x+1" ; "q(x)=2x+1" ; "dom q = dom f" (wavy underline).
  (The right half of Board 6, p = f o g, and a+b=b+a / a:b != b:a belong to segment 20.)
Source: work/audio.mp3, [2037.94 s, 2180.18 s], target duration 142.24 s.
Times below are local: t_local = t_abs - 2037.94 (faster-whisper word timestamps, work/timestamps.json).

Colours: f = blue (OBJ1), g = green (OBJ2), q = orange (BUILD: the machine built from parts).

local  | abs      | spoken cue                                                   | visual action
  0.00 | 2037.94  | "But there's one other important way of combining functions"  | FadeOut seg18 content except f(x)=2x, g(x)=x+1
  0.70 | 2038.64  | "other important way of combining"                           | f(x)=2x, g(x)=x+1 move to one line (board 6)
 15.68 | 2053.62  | "It's called composition of functions"                       | title -> "Composition of functions"
 24.64 | 2062.58  | "the f machine f of x is 2x"                                 | Indicate f(x)=2x
 29.18 | 2067.12  | "We run x through"                                           | input arrow + x
 30.24 | 2068.18  | "the f machine"                                              | Create f-machine box
 31.42 | 2069.36  | "The output will be 2x"                                      | middle arrow + 2x
 34.40 | 2072.34  | "Now we run the output of the f machine"                     | Indicate 2x
 36.52 | 2074.46  | "into the g machine"                                         | Create g-machine box
 38.90 | 2076.84  | "Now what does the g machine do?"                            | Indicate g box
 41.74 | 2079.68  | "x plus 1 means 1 more than the input"                       | Indicate g(x)=x+1
 51.38 | 2089.32  | "if the input is 2x"                                         | Indicate 2x
 52.40 | 2090.34  | "the output will be 2x plus 1"                               | output arrow + 2x+1
 55.50 | 2093.44  | "these two together ... one function machine"                | Create outer box
 61.14 | 2099.08  | "which I'll call the q machine"                              | Write "q-machine" (spoken, not on board)
 63.40 | 2101.34  | "what happens for the q machine is what?"                    | Indicate outer box
 64.92 | 2102.86  | "x runs into the f machine"                                  | Indicate x, then f box
 67.10 | 2105.04  | "the output of the f machine becomes the input of the g m."  | Indicate 2x, then g box
 71.46 | 2109.40  | "the output of the g machine is then the output of the q m." | Indicate 2x+1, then outer box
 77.18 | 2115.12  | "built with component parts here"                            | Indicate f box and g box
 83.98 | 2121.92  | "the first variable is related to the second variable"       | Indicate x, then 2x
 89.60 | 2127.54  | "to the third variable"                                      | Indicate 2x+1
 92.28 | 2130.22  | "relate the first variable to the third variable"            | Indicate x and 2x+1 together
 94.78 | 2132.72  | "And the way we write that"                                  | Write q = g o f
 99.52 | 2137.46  | "it's a little circle, like a dot"                           | Indicate the circle
104.68 | 2142.62  | "it's g circle f"                                            | Indicate g o f
108.36 | 2146.30  | "You write it this way"                                      | Write -> q(x) = g(f(x))
115.06 | 2153.00  | "you apply f to x"                                           | Indicate f(x) and the f box
117.14 | 2155.08  | "and then apply g to the result"                             | Indicate g( ) and the g box
118.20 | 2156.14  | (end of "result")                                            | underline g(f(x)) (board), gold frame
122.28 | 2160.22  | "q of x is just 2x plus 1"                                   | Write q(x) = 2x+1
127.10 | 2165.04  | "the domain of the q machine is the same as the domain of f" | Write dom q = dom f, wavy underline
132.94 | 2170.88  | "is what goes into the f machine"                            | Indicate x and the f box
134.52 | 2172.46  | "the output, the image of the q machine"                     | Indicate 2x+1
138.36 | 2176.30  | "is the image of the g machine"                              | Indicate g box and 2x+1
140.40 | 2178.34  | "just this particular thing"                                 | Indicate 2x+1
142.24 | 2180.18  | (start of segment 20: "Now this type of function combination")| end

Off-board (to report): the label "q-machine" above the outer box (spoken "the q machine", the
board has no label). The colours. Nothing about f's outputs having to lie in dom g is said or
written, so no such caveat is shown.

Revised after review (2026-12-24); this overrides the table above:
- the diagram and the formulas are centred on the screen;
- g(f(x)) and "dom q = dom f" are marked by a light zoom, no longer underlined.
"""

import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "assets"))
from manim import *
from charte import *

T0 = 2037.94       # absolute start of the sequence in audio.mp3
DURATION = 142.24  # 2180.18 - 2037.94


def flow(start, end, color=INK):
    """Fleche droite d'un schema de machines (sans marge)."""
    return Arrow(start, end, color=color, stroke_width=3, buff=0, tip_length=0.18,
                 max_tip_length_to_length_ratio=0.3)


def machine(name, color, center, width=1.6, height=0.85):
    box = Rectangle(width=width, height=height, color=color, stroke_width=3).move_to(center)
    lab = Tex(name, font_size=F_LABEL, color=color).move_to(center)
    return VGroup(box, lab)


class Lecture02Seg19(Scene):
    def until(self, t):
        """Attend jusqu'au temps local t (s), cale sur la table des reperes."""
        dt = t - self.renderer.time
        if dt > 1 / 60:
            self.wait(dt)

    def cue(self, start, end, *anims):
        self.until(start)
        self.play(*anims, run_time=end - start)

    def construct(self):
        prev = final_state(__file__, 18)
        self.add(*prev.mobjects)
        head, lf, lg = prev.head, prev.keep.lf, prev.keep.lg

        hl = dict(color=BUILD, scale_factor=1.08)
        hb = dict(color=GOLD_T, scale_factor=1.05)   # pour les objets orange (q)
        XC = 0.0                                       # tout est centre

        # 2037.94 "But there's one other important way of combining functions"
        self.cue(0.0, 0.5, *[FadeOut(m) for m in others(self, head, *lf[0:3], *lg[0:3])])
        fg = formula("f(x)", "=", "2x", r",\quad", "g(x)", "=", "x+1")
        fg[0].set_color(OBJ1); fg[4].set_color(OBJ2)
        fg.move_to(np.array([XC, -0.7, 0]))
        self.cue(0.70, 1.90, ReplacementTransform(VGroup(*lf[0:3]), VGroup(*fg[0:3])),
                 ReplacementTransform(VGroup(*lg[0:3]), VGroup(*fg[4:7])), FadeIn(fg[3]))

        # 2053.62 "It's called composition of functions"
        head2 = title("Composition of functions")
        self.cue(15.68, 16.88, FadeTransform(head, head2))
        # 2062.58 "the f machine f of x is 2x"
        self.cue(24.64, 25.84, Indicate(VGroup(*fg[0:3]), **hl))

        # ---- Machine diagram (board 6, left), centred ----
        Y = 1.65
        fm = machine(r"$f$-machine", OBJ1, np.array([-1.9, Y, 0]), width=2.0)
        gm = machine(r"$g$-machine", OBJ2, np.array([1.9, Y, 0]), width=2.0)
        a_in = flow(np.array([-5.0, Y, 0]), fm[0].get_left())
        a_mid = flow(fm[0].get_right(), gm[0].get_left())
        a_out = flow(gm[0].get_right(), np.array([5.0, Y, 0]))
        l_in = formula("x").next_to(a_in, UP, buff=0.12).shift(LEFT * 0.2)
        l_mid = formula("2x").next_to(a_mid, UP, buff=0.12)
        l_out = formula("2x+1").next_to(a_out, UP, buff=0.12).shift(RIGHT * 0.1)
        outer = SurroundingRectangle(VGroup(fm, gm), color=BUILD, stroke_width=W_FRAME, buff=0.2)
        l_q = Tex(r"$q$-machine", font_size=F_LABEL, color=BUILD).next_to(outer, UP, buff=0.12)

        # 2067.12 "We run x through" / 2068.18 "the f machine"
        self.cue(29.18, 29.98, GrowArrow(a_in), Write(l_in))
        self.cue(30.24, 31.24, Create(fm[0]), Write(fm[1]))
        # 2069.36 "The output will be 2x"
        self.cue(31.42, 32.62, GrowArrow(a_mid), Write(l_mid))
        # 2072.34 "Now we run the output of the f machine" / 2074.46 "into the g machine"
        self.cue(34.40, 35.40, Indicate(l_mid, **hl))
        self.cue(36.52, 37.72, Create(gm[0]), Write(gm[1]))
        # 2076.84 "Now what does the g machine do?"
        self.cue(38.90, 39.90, Indicate(gm, **hl))
        # 2079.68 "x plus 1 means 1 more than the input"
        self.cue(41.74, 42.94, Indicate(VGroup(*fg[4:7]), **hl))
        # 2089.32 "if the input is 2x" / 2090.34 "the output will be 2x plus 1"
        self.cue(51.38, 52.38, Indicate(l_mid, **hl))
        self.cue(52.40, 53.80, GrowArrow(a_out), Write(l_out))
        # 2093.44 "these two together can be thought of as being one function machine"
        self.cue(55.50, 57.30, Create(outer))
        # 2099.08 "which I'll call the q machine"  (label: spoken, not on board)
        self.cue(61.14, 61.94, Write(l_q))
        # 2101.34 "what happens for the q machine is what?"
        self.cue(63.40, 64.40, Indicate(VGroup(outer, l_q), **hb))
        # 2102.86 "x runs into" / 2103.88 "the f machine"
        self.cue(64.92, 65.82, Indicate(VGroup(l_in, a_in), **hl))
        self.cue(65.94, 66.84, Indicate(fm, **hl))
        # 2105.04 "the output of the f machine becomes" / 2108.14 "the input of the g machine"
        self.cue(67.10, 68.10, Indicate(VGroup(l_mid, a_mid), **hl))
        self.cue(70.20, 71.10, Indicate(gm, **hl))
        # 2109.40 "the output of the g machine" / 2112.32 "is then the output of the q machine"
        self.cue(71.46, 72.46, Indicate(VGroup(l_out, a_out), **hl))
        self.cue(74.38, 75.38, Indicate(VGroup(outer, l_q), **hb))
        # 2115.12 "built with component parts here"
        self.cue(77.18, 78.38, Indicate(VGroup(fm, gm), **hl))
        # 2121.92 "the first variable" / 2123.98 "is related to the second variable"
        self.cue(83.98, 84.98, Indicate(l_in, **hl))
        self.cue(86.04, 87.04, Indicate(l_mid, **hl))
        # 2127.54 "to the third variable"
        self.cue(89.60, 90.60, Indicate(l_out, **hl))
        # 2130.22 "relate the first variable to the third variable"
        self.cue(92.28, 93.48, Indicate(l_in, **hl), Indicate(l_out, **hl))

        # ---- Notation ----
        ql = formula("q", "=", "g", r"\circ", "f", r"\;\rightarrow\;",
                     "q(x)", "=", "g(", "f(x)", ")", size=F_MAIN)
        ql[0].set_color(BUILD); ql[2].set_color(OBJ2); ql[4].set_color(OBJ1)
        ql[6].set_color(BUILD); ql[8].set_color(OBJ2); ql[10].set_color(OBJ2); ql[9].set_color(OBJ1)
        ql.move_to(np.array([XC, 0.2, 0]))
        qbox = boxed(ql)

        # 2132.72 "And the way we write that"
        self.cue(94.78, 95.98, Write(VGroup(*ql[0:5])))
        # 2137.46 "it's a little circle, like a dot"
        self.cue(99.52, 100.52, Indicate(ql[3], color=BUILD, scale_factor=1.6))
        # 2142.62 "it's g circle f"
        self.cue(104.68, 105.68, Indicate(VGroup(*ql[2:5]), **hl))
        # 2146.30 "You write it this way"
        self.cue(108.36, 109.86, Write(VGroup(*ql[5:])))
        # 2153.00 "you apply f to x"
        self.cue(115.06, 116.06, Indicate(ql[9], **hl), Indicate(fm, **hl))
        # 2155.08 "and then apply g to the result"
        self.cue(117.14, 118.14, Indicate(VGroup(ql[8], ql[10]), **hl), Indicate(gm, **hl))
        # g(f(x)): a light zoom instead of the board's underline
        self.cue(118.20, 119.10, Indicate(VGroup(*ql[8:11]), color=BUILD, scale_factor=1.1))
        self.cue(119.20, 120.20, Create(qbox))

        # 2160.22 "q of x is just 2x plus 1"
        qx = formula("q(x)", "=", "2x+1", size=F_MAIN)
        qx[0].set_color(BUILD)
        qx.move_to(np.array([XC, -1.38, 0]))
        self.cue(122.28, 123.28, Write(VGroup(*qx[0:2])))
        self.cue(123.30, 124.50, Write(qx[2]))

        # 2165.04 "the domain of the q machine" / 2167.20 "is the same as the domain of f"
        dq = formula(r"\mathrm{dom}\,", "q", "=", r"\mathrm{dom}\,", "f", size=F_MAIN)
        dq[1].set_color(BUILD); dq[4].set_color(OBJ1)
        dq.move_to(np.array([XC, -2.05, 0]))
        self.cue(127.10, 128.40, Write(VGroup(*dq[0:2])))
        self.cue(129.26, 130.50, Write(VGroup(*dq[2:])))
        self.cue(130.60, 131.60, Indicate(dq, color=BUILD, scale_factor=1.08))
        # 2170.88 "is what goes into the f machine"
        self.cue(132.94, 133.94, Indicate(VGroup(l_in, a_in), **hl), Indicate(fm, **hl))
        # 2172.46 "the output, the image of the q machine"
        self.cue(134.52, 135.52, Indicate(l_out, **hl))
        # 2176.30 "is the image of the g machine"
        self.cue(138.36, 139.36, Indicate(gm, **hl), Indicate(l_out, **hl))
        # 2178.34 "just this particular thing"
        self.cue(140.40, 141.40, Indicate(l_out, **hl))

        self.head = head2
        self.keep = SimpleNamespace(ql=ql)
        self.until(DURATION)
