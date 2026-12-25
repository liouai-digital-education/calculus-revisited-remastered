"""
Lecture 3, sequence 15 - Making the input axis horizontal: rotate through 90 degrees, then flip.
Board 3 (right, bottom), axes only: the wanted axes (x up, y to the right) with "?"; column: usual axes with a
counterclockwise arc marked 90 degrees, then x up and y to the left, then x up and y to the right, with
"flip" wrt. x-axis written between the last two.
Source: work/audio.mp3, [1310.34 s, 1437.66 s], target duration 127.32 s.
Times below are local: t_local = t_abs - 1310.34 (faster-whisper word timestamps, work/timestamps.json).

local  | abs     | spoken cue                                                  | visual action
  0.10 | 1310.44 | "What the real problem is"                                  | x1, y1 and the arrows leave
  7.10 | 1317.44 | "looking at the input being along the vertical axis"        | "input" beside the y-axis
 10.20 | 1320.54 | "and the output along the horizontal axis"                  | "output" beside the x-axis
 19.00 | 1329.34 | "aren't we used to having y over here?"                     | graph to the left; new axes, y horizontal
 25.00 | 1335.34 | "plotting the output along this axis"                       | x vertical
 28.80 | 1339.14 | "given this graph"                                          | Indicate the curve
 30.80 | 1341.14 | "how do you arrive at this one?"                            | ? in the new axes
 34.00 | 1344.34 | "somehow or other"                                          | new axes leave; graph back to the centre
 47.00 | 1357.34 | "start with this kind of a setup"                           | arc from the x-axis to the y-axis, 90 degrees
 49.50 | 1359.84 | "rotate through a positive 90 degrees"                      | the graph turns counterclockwise
 57.20 | 1367.54 | "Our x-axis would be the way we want it"                    | Indicate x
 59.80 | 1370.14 | "the y-axis would now have the opposite sense"              | the y-axis highlighted
 74.40 | 1384.74 | "Flip with respect to the x-axis"                           | Write it; the x-axis highlighted
 78.70 | 1389.04 | "That means fold this thing over"                           | the graph folds over around the x-axis
 81.90 | 1392.24 | "a 90 degree rotation followed by a folding over"           | Write the two steps
 91.00 | 1401.34 | "the input has to be along the horizontal axis"             | "input" under the y-axis
 97.50 | 1407.84 | "the output along the vertical axis"                        | "output" beside the x-axis
102.20 | 1412.54 | "if we don't insist on this ... two separate diagrams"      | first graph on the left, new one on the right
109.00 | 1419.34 | "two different equations for giving the same curve"         | y = f(x), x = f^-1(y) by the first graph
118.00 | 1428.34 | "make sure that the input is along the horizontal axis"     | Indicate y in the new graph
127.32 | 1437.66 | (start of segment 16)                                       | end

After the rotation the x-axis is vertical, so the flip is a left-right fold. The figure slides sideways
before the turn, after it and after the flip, only to stay centred. Every point is carried by the
same matrix as the axes: (x, y) goes to (-y, x), then to (y, x), which is the graph of f^-1.
Off-board (to report): the curve (the board has the axes only here; it is the curve of segment 14), the words
"input", "output" (spoken), the sentence naming the two steps.
"""

import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "assets"))
from manim import *
from charte import *

T0 = 1310.34       # absolute start of the sequence in audio.mp3
DURATION = 127.32  # 1437.66 - 1310.34

X_END, Y_END, STUB = 3.9, 4.1, 0.35      # longueurs des demi-axes


def motion(turn, fold):
    """Matrice : rotation de turn (rad), puis pli de fold (rad) autour de l'axe vertical de l'ecran."""
    c, s, k = np.cos(turn), np.sin(turn), np.cos(fold)
    return np.array([[k * c, -k * s, 0], [s, c, 0], [0, 0, 0]])


class Lecture03Seg15(Scene):
    def until(self, t):
        """Attend jusqu'au temps local t (s), cale sur la table des reperes."""
        dt = t - self.renderer.time
        if dt > 1 / 60:
            self.wait(dt)

    def cue(self, start, end, *anims):
        self.until(start)
        self.play(*anims, run_time=end - start)

    def construct(self):
        # ---- Final state of seg14 ----
        prev = final_state(__file__, 14)
        self.add(*prev.mobjects)
        head, k = prev.head, prev.keep

        def half_axis(a, b):
            return Arrow(a, b, buff=0, color=MUTED, stroke_width=W_AXIS, tip_length=TIP,
                         max_tip_length_to_length_ratio=1, max_stroke_width_to_length_ratio=100)

        def graph(origin, s=1.0, turn=0.0, fold=0.0, color=OBJ1):
            """Axes, courbe et lettres dans la position (turn, fold) ; memes points partout, seule la matrice change."""
            o = np.array([*origin, 0.0])
            m = motion(turn, fold) * s
            curve = ParametricFunction(lambda t: np.array([0.52 * t, 0.42 * 8.8 ** (t / 5.9), 0]),
                                       t_range=[0, 5.9, 0.02], color=color, stroke_width=W_CURVE)
            g = VGroup(half_axis(LEFT * STUB, RIGHT * X_END), half_axis(DOWN * STUB, UP * Y_END), curve)
            for part in g.get_family():
                if len(part.points):
                    part.points = o + part.points @ m.T
            lx = formula("x", color=MUTED, size=F_LABEL)
            ly = formula("y", color=MUTED, size=F_LABEL)
            lx.move_to(o + m @ (RIGHT * X_END) + 0.25 * unit(motion(turn, fold) @ RIGHT))
            # pendant le pli, la lettre y passe sous le pied de l'axe vertical
            tip = np.array([-np.cos(fold) * np.sin(turn), np.cos(turn), 0])
            dip = (STUB * s + 0.32) * np.sin(fold) if 0 < fold < PI else 0
            ly.move_to(o + (Y_END * s + 0.25) * tip + DOWN * dip)
            g.add(lx, ly)
            return g

        def unit(v):
            return v / max(np.linalg.norm(v), 1e-9)

        # ---- Input on the vertical axis ----
        O1 = (-1.75, -2.45)
        G = graph(O1)
        self.cue(0.10, 0.60, *[FadeOut(m) for m in others(self, head, k.ax, k.nx, k.ny, k.curve, k.e1, k.e2)])
        e1, e2 = k.e1, k.e2
        self.cue(0.60, 2.00, ReplacementTransform(k.ax, VGroup(G[0], G[1])), ReplacementTransform(k.curve, G[2]),
                 ReplacementTransform(k.nx, G[3]), ReplacementTransform(k.ny, G[4]))
        self.remove(*G.submobjects)
        self.add(G)
        # 1317.5 "looking at the input being along the vertical axis"
        w_in = body("input", BUILD).next_to(G[1].get_end(), LEFT, buff=0.25).shift(DOWN * 0.15)
        w_out = body("output", BUILD).next_to(G[0].get_end(), DOWN, buff=0.2).shift(UP * 0.05 + LEFT * 0.6)
        self.cue(7.10, 8.30, FadeIn(w_in))
        self.cue(10.20, 11.40, FadeIn(w_out))

        # ---- The wanted axes ----
        # 1328.3 "when y is the input, aren't we used to having y over here?"
        s = 0.72
        L = graph((-5.0, -1.55), s)
        self.cue(17.60, 18.10, FadeOut(w_in, w_out, e1, e2))
        self.cue(18.10, 19.60, ReplacementTransform(G, L))
        W = graph((1.9, -1.55), s, PI / 2, PI)
        self.cue(20.60, 22.40, GrowArrow(W[1]), FadeIn(W[4]))
        # 1334.26 "And then plotting the output along this axis."
        self.cue(25.00, 26.60, GrowArrow(W[0]), FadeIn(W[3]))
        # 1338.9 "given this graph, how do you arrive at this one?"
        self.cue(28.80, 30.20, Indicate(L[2], color=BUILD, scale_factor=1))
        ask = formula("?", color=BUILD, size=72).move_to(np.array([3.3, 0.1, 0]))
        self.cue(30.80, 31.80, FadeIn(ask, scale=1.5))

        # ---- Rotation ----
        # 1344.2 "You see, somehow or other"
        O2 = (0.0, -2.2)
        side = 1.9                       # decalage qui centre la figure a l'arret
        G = graph((-side, O2[1]))
        self.cue(34.00, 34.60, FadeOut(ask, W[0], W[1], W[3], W[4]))
        self.cue(34.60, 36.20, ReplacementTransform(L, G))
        self.cue(44.80, 46.00, G.animate.shift(RIGHT * side))
        # 1356.8 "if we start with this kind of a setup"
        o2 = np.array([*O2, 0.0])
        arc = Arc(radius=1.1, start_angle=0.06, angle=PI / 2 - 0.12, arc_center=o2, color=BUILD, stroke_width=3)
        arc.add_tip(tip_length=0.18, tip_width=0.18)
        deg = formula(r"90^\circ", color=BUILD).move_to(o2 + 1.6 * np.array([np.cos(0.42), np.sin(0.42), 0]))
        self.cue(46.60, 48.40, Create(arc), FadeIn(deg))
        # 1359.6 "let's rotate through a positive 90 degrees"
        self.cue(49.30, 49.70, FadeOut(arc, deg))
        self.cue(49.70, 53.60, UpdateFromAlphaFunc(G, lambda m, a: m.become(graph(O2, turn=a * PI / 2))))
        self.cue(54.20, 55.60, G.animate.shift(RIGHT * side))
        O3 = (side, O2[1])
        # 1366.76 "Our x-axis would be the way we want it"
        self.cue(56.60, 58.60, Indicate(VGroup(G[0], G[3]), color=INK, scale_factor=1.05))
        # 1369.6 "but the y-axis would now have the opposite sense"
        self.cue(60.00, 64.60, VGroup(G[1], G[4]).animate(rate_func=there_and_back_with_pause).set_color(WRONG))

        # ---- Flip ----
        def step(*parts):
            return Tex(*parts, font_size=F_BODY).move_to(np.array([0, 2.6, 0]))

        # 1384.78 "Flip with respect to the x-axis."
        flip = step(r"Flip with respect to the $x$-axis")
        self.cue(74.40, 77.60, Write(flip), VGroup(G[0], G[3]).animate.set_color(BUILD))
        # 1390.12 "That means fold this thing over."
        self.cue(78.90, 81.60, UpdateFromAlphaFunc(G, lambda m, a: self.folded(m, graph(O3, turn=PI / 2, fold=a * PI))))
        # 1392.12 "a 90 degree rotation followed by a folding over"
        both = step(r"$90^\circ$ rotation, then flip with respect to the $x$-axis")
        self.cue(81.80, 82.30, FadeOut(flip), VGroup(G[0], G[3]).animate.set_color(MUTED))
        self.cue(82.30, 86.60, Write(both, rate_func=linear))
        self.cue(87.00, 88.40, G.animate.shift(LEFT * 2 * side))
        # 1401.4 "the input has to be along the horizontal axis"
        w_in = body("input", BUILD).next_to(G[1].get_end(), DOWN, buff=0.22).shift(LEFT * 0.25)
        w_out = body("output", BUILD).next_to(G[0].get_end(), LEFT, buff=0.3).shift(DOWN * 0.15)
        self.cue(91.30, 92.50, FadeIn(w_in))
        # 1407.8 "and the output along the vertical axis."
        self.cue(97.70, 98.90, FadeIn(w_out))

        # ---- Two diagrams, one curve ----
        # 1412.5 "if we don't insist on this, there is no reason why we have to use two separate diagrams."
        L = graph((-5.0, -1.55), s)
        R = graph((2.3, -1.55), s, PI / 2, PI)
        self.cue(101.60, 102.10, FadeOut(both, w_in, w_out))
        self.cue(102.10, 103.60, ReplacementTransform(G, R))
        self.cue(103.80, 104.80, FadeIn(L))
        # 1419.0 "these are two different equations for giving the same curve."
        n1 = formula("y=f(x)", color=OBJ1).move_to(np.array([-1.75, 1.0, 0]))
        n2 = formula("x=f^{-1}(y)", color=OBJ2).move_to(np.array([-1.75, 0.4, 0])).align_to(n1, LEFT)
        self.cue(109.00, 110.60, Write(n1))
        self.cue(110.80, 112.60, Write(n2))
        self.cue(113.60, 115.20, Indicate(L[2], color=BUILD, scale_factor=1))
        # 1429.5 "make sure that the input is along the horizontal axis"
        self.cue(119.40, 122.60, VGroup(R[1], R[4]).animate(rate_func=there_and_back_with_pause).set_color(BUILD))

        self.head = head
        self.keep = SimpleNamespace()
        self.until(DURATION)

    @staticmethod
    def folded(m, new):
        """Pli : l'axe x garde sa mise en evidence."""
        new[0].set_color(BUILD)
        new[3].set_color(BUILD)
        return m.become(new)
