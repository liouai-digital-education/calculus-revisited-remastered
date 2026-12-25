"""
Lecture 3, sequence 11 - Aside: continuous and discrete variables; data can double back.
Board 2 (right, bottom): axes and six crosses, about (1.0, 1.4), (2.1, 3.8), (3.7, 6.3), (5.1, 5.1),
(5.5, 2.6), (5.9, 0); added live [dark]: a horizontal line through the second cross, q on the y-axis,
then one more cross on that line at about (7.5, 3.8).
Source: work/audio.mp3, [992.42 s, 1061.24 s], target duration 68.82 s.
Times below are local: t_local = t_abs - 992.42 (faster-whisper word timestamps, work/timestamps.json).

local  | abs    | spoken cue                                                   | visual action
  0.10 | 992.52 | "And by the way, as an aside"                                | boxed result and falling curve leave
  4.90 | 997.32 | "a continuous variable"                                      | "Continuous variable" under the curve
  7.40 | 999.82 | "defined on a whole interval"                                | highlight the interval on the x-axis
 10.20 | 1002.62| "a discrete variable"                                        | "Discrete variable" on the right
 11.70 | 1004.12| "isolated pieces of data"                                    | six isolated crosses
 13.60 | 1006.02| "Notice, for example, if you plot y versus x"                | everything leaves but one pair of axes,
       |        |                                                              | which goes to the centre
 19.00 | 1011.42| "for a particular value of x"                                | dashed vertical from the x-axis
 20.80 | 1013.22| "you measure a value of y"                                   | dashed horizontal; first cross
 23.00 | 1015.42| "the data can double back"                                   | the five other crosses, one by one
 34.50 | 1026.92| "the curve doubles back here"                                | highlight the falling crosses
 40.20 | 1032.62| "no two different pieces of data have the same y-coordinate" | dashed horizontals to the y-axis
 45.60 | 1038.02| "given this point here"                                      | Indicate the second cross
 46.90 | 1039.32| "as being q"                                                 | q, horizontal line at level q
 50.10 | 1042.52| "only one piece of data that has its y-coordinate equal to q"| Indicate the second cross
 57.20 | 1049.62| "possible that another piece of data"                        | one more cross on the line
 68.82 | 1061.24| (start of segment 12)                                        | end

Off-board (to report): the comparison "Continuous variable" / "Discrete variable" (spoken), the highlighted
interval, the dashed guides of the first measurement and the five dashed horizontals (the sixth cross is on the x-axis).
"""

import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "assets"))
from manim import *
from charte import *

T0 = 992.42        # absolute start of the sequence in audio.mp3
DURATION = 68.82   # 1061.24 - 992.42

DATA = [(1.0, 1.4), (2.1, 3.8), (3.7, 6.3), (5.1, 5.1), (5.5, 2.6), (5.9, 0)]


class Lecture03Seg11(Scene):
    def until(self, t):
        """Attend jusqu'au temps local t (s), cale sur la table des reperes."""
        dt = t - self.renderer.time
        if dt > 1 / 60:
            self.wait(dt)

    def cue(self, start, end, *anims):
        self.until(start)
        self.play(*anims, run_time=end - start)

    def construct(self):
        # ---- Final state of seg10 ----
        prev = final_state(__file__, 10)
        self.add(*prev.mobjects)
        head, k = prev.head, prev.keep
        axl, axr, nl, nr, rise = k.axl, k.axr, k.nl, k.nr, k.rise
        self.cue(0.10, 0.60, *[FadeOut(m) for m in others(self, head, axl, axr, nl, nr, rise)])

        def cross_at(axis, xy, color=OBJ1, size=F_MAIN):
            return formula(r"\times", color=color, size=size).move_to(axis.c2p(*xy))

        # ---- Continuous / discrete ----
        # 997.66 "a continuous variable, meaning one that's defined on a whole interval"
        cont = body("Continuous variable").move_to(np.array([-3.3, -2.4, 0]))
        interval = Line(axl.c2p(1.0, 0), axl.c2p(6.2, 0), color=BUILD, stroke_width=6)
        self.cue(4.90, 6.40, Write(cont))
        self.cue(7.40, 9.40, Create(interval))
        # 1002.54 "and a discrete variable, meaning where you get isolated pieces of data."
        disc = body("Discrete variable").move_to(np.array([3.3, 0, 0])).align_to(cont, UP)
        small = VGroup(*[cross_at(axr, xy, size=F_BODY) for xy in DATA])
        self.cue(10.20, 11.50, Write(disc))
        self.cue(11.70, 13.40, LaggedStart(*[FadeIn(m) for m in small], lag_ratio=0.4))

        # ---- Data plot ----
        # 1005.98 "Notice, for example, if you plot y versus x"
        ax = axes([-0.6, 8.6, 1], [-0.6, 7.2, 1], 7.8, 5.0, axis_config={"include_ticks": False})
        ax.shift(np.array([0, -0.3, 0]) - ax.get_center())
        nx, ny = axis_names(ax)
        self.cue(13.80, 14.30, *[FadeOut(m) for m in others(self, head, axr)])
        self.cue(14.30, 15.70, ReplacementTransform(axr, ax))
        self.cue(15.70, 16.20, FadeIn(nx, ny))
        P = ax.c2p
        marks = VGroup(*[cross_at(ax, xy) for xy in DATA])
        # 1011.80 "a particular value of x, you measure a value of y"
        x0, y0 = DATA[0]
        foot, up = point(P(x0, 0), BUILD), guide(P(x0, 0), P(x0, y0 - 0.25), BUILD)
        side = guide(P(x0 - 0.2, y0), P(0, y0), BUILD)
        self.cue(19.00, 20.40, FadeIn(foot), Create(up))
        self.cue(20.60, 22.00, FadeIn(marks[0]), Create(side))
        self.cue(22.30, 22.80, FadeOut(foot, up, side))
        # 1015.88 "notice that the data can double back"
        self.cue(23.00, 27.00, LaggedStart(*[FadeIn(m, scale=1.8) for m in marks[1:]], lag_ratio=0.8))
        # 1026.40 "the curve doubles back here"
        self.cue(34.20, 37.00, *[m.animate(rate_func=there_and_back_with_pause).set_color(BUILD)
                                 for m in marks[3:]])
        # 1032.78 "no two different pieces of data have the same y-coordinate."
        levels = VGroup(*[guide(P(x - 0.25, y), P(0, y)) for x, y in DATA[:5]])
        self.cue(40.20, 43.20, LaggedStart(*[Create(g) for g in levels], lag_ratio=0.5))
        self.cue(44.60, 45.10, FadeOut(levels))
        # 1038.18 "given this point here as being q"
        self.cue(45.60, 46.80, Indicate(marks[1], color=BUILD, scale_factor=1.5))
        yq = DATA[1][1]
        q = formula("q", color=BUILD).move_to(P(0, yq) + LEFT * 0.32)
        line_l = Line(P(0, yq), P(1.85, yq), color=BUILD, stroke_width=W_BUILD)
        line_r = Line(P(2.35, yq), P(7.25, yq), color=BUILD, stroke_width=W_BUILD)
        self.cue(46.90, 47.60, FadeIn(q))
        self.until(47.70)
        self.play(Create(line_l), run_time=0.5, rate_func=linear)
        self.play(Create(line_r), run_time=1.3, rate_func=linear)
        # 1042.94 "only one piece of data that has its y-coordinate equal to q."
        self.cue(50.10, 51.50, Indicate(marks[1], color=BUILD, scale_factor=1.5))
        # 1050.04 "another piece of data will have the same coordinate."
        twin = cross_at(ax, (7.5, yq), BUILD)
        self.cue(57.20, 58.40, FadeIn(twin, scale=2))

        self.head = head
        self.keep = SimpleNamespace(ax=ax, nx=nx, ny=ny)
        self.until(DURATION)
