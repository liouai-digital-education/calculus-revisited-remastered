"""
Lecture 2, sequences 13-14 - Graph of the refined s (0, then 16t^2, then levels off at 16t_G^2);
aside: 1:1 in the falling strip, not 1:1 after impact; why domains are usually intervals.
Board 2 (right half, bottom): axes s and t, curve 0 for t<0, rising, then flat; t1 t2 in the rising part
and t3 t4 in the flat part, with projection lines.
Source: work/audio.mp3, [999.40 s, 1108.00 s], target duration 108.60 s.
Times below are local: t_local = t_abs - 999.40 (faster-whisper word timestamps, work/timestamps.json).

local  | abs      | spoken cue                                                   | visual action
  0.00 |  999.40  | "If we wanted to graph this"                                 | final state of seg08 on screen
  0.86 | 1000.26  | "graph this"                                                 | Create axes, FadeIn names s, t
  4.74 | 1004.14  | "our previous result"                                        | Indicate s = 16t^2
  6.06 | 1005.46  | "the graph is not this"                                      | Create full parabola (red)       [ILLUSTRATION]
  6.80 | 1006.20  | "this."                                                      | Cross it out                     [ILLUSTRATION]
  8.00 | 1007.40  | "The graph is what?"                                         | FadeOut parabola + cross
  9.56 | 1008.96  | "The distance is 0 until t equals 0"                         | Create s=0 for t<0, Indicate row 1
 12.70 | 1012.10  | "Then the distance that falls increases"                     | Create 16t^2 part, Indicate row 2
 16.80 | 1016.20  | "hits the ground"                                            | t_G tick, label, dashed guide
 18.10 | 1017.50  | "and then it levels off like this"                           | Create flat part, Indicate row 3
 25.04 | 1024.44  | "this curve here"                                            | Indicate rising part
 27.70 | 1027.10  | "one-to-one function"                                        | Write caption "1:1" (green)      [ILLUSTRATION]
 30.44 | 1029.84  | "pick two different times"                                   | two vertical dashed lines (green)
 34.88 | 1034.28  | "two different distances"                                    | horizontal projections to s axis
 36.40 | 1035.80  | "Two different times cannot yield the same distance"         | Indicate the two projections
 43.04 | 1042.44  | "let's call this t1"                                         | FadeIn t_1
 44.00 | 1043.40  | "and t2"                                                     | FadeIn t_2
 48.20 | 1047.60  | "once the thing hits the ground"                             | Indicate flat part
 49.76 | 1049.16  | "no longer one-to-one"                                       | Write caption "not 1:1" (red)    [ILLUSTRATION]
 52.32 | 1051.72  | "for any two values of t"                                    | t_3, t_4 vertical lines + labels [board, never spoken]
 56.20 | 1055.60  | "same s value"                                               | one horizontal projection to s axis
 63.68 | 1063.08  | "what t is"                                                  | Indicate t_3, t_4 lines
 66.26 | 1065.66  | "16t sub g squared"                                          | label 16t_G^2 on s axis [ILLUSTRATION], Indicate row 3 value
 68.92 | 1068.32  | "Now, that was just an aside."                               | FadeOut aside marks (t1..t4, projections, captions)
 82.42 | 1081.82  | "over some time interval"                                    | interval highlighted on t axis   [ILLUSTRATION]
 86.46 | 1085.86  | "for one hour"                                               | Indicate the interval
101.34 | 1100.74  | "a connected interval"                                       | Write caption "Domain: a connected interval" [ILLUSTRATION]
108.60 | 1108.00  | (start of segment 10: "In other words, a very special type of domain") | end

Off-board (to report): the rejected parabola and its cross, the captions "1:1" / "not 1:1",
the label 16t_G^2 on the s axis, the t_G tick, the interval highlight and its caption. t_3, t_4 are on
the board but never spoken (shown with "for any two values of t").

Revised after review (2026-12-24); this overrides the table above:
- "Domain: a connected interval" stands under the graph;
- captions say "One-to-one" / "Not one-to-one", not "1:1".
"""

import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "assets"))
from manim import *
from charte import *

T0 = 999.40        # absolute start of the sequence in audio.mp3
DURATION = 108.60  # 1108.00 - 999.40


class Lecture02Seg09(Scene):
    def until(self, t):
        """Attend jusqu'au temps local t (s), cale sur la table des reperes."""
        dt = t - self.renderer.time
        if dt > 1 / 60:
            self.wait(dt)

    def cue(self, start, end, *anims):
        self.until(start)
        self.play(*anims, run_time=end - start)

    def construct(self):
        # ---- Final state of seg08 ----
        prev = final_state(__file__, 8)
        self.add(*prev.mobjects)
        eq, g = prev.keep.eq, prev.keep.pw[0]
        row1, row2 = g[7:12], g[12:23]
        val3, row3 = g[23:28], g[23:33]

        # ---- Graph (board 2, right half, bottom) ----
        TG, K = 2.0, 0.5                     # schematic units: t_G = 2, s = K t^2 (no scale on board)
        SG = K * TG ** 2                     # 16 t_G^2 level
        ax = axes([-1.5, 4.2, 1], [-0.4, 2.5, 1], 5.4, 4.6, axis_config={"include_ticks": False})
        ax.shift(np.array([2.1, -2.0, 0]) - ax.c2p(0, 0))
        lt, ls = axis_names(ax, "t", "s")
        # 1000.26 "graph this"
        self.cue(0.86, 2.36, Create(ax), FadeIn(lt), FadeIn(ls))
        # 1004.14 "our previous result"
        self.cue(4.74, 5.74, Indicate(eq, color=GOLD_T, scale_factor=1.1))

        # Rejected graph (illustration): the full parabola s = 16t^2
        para = ax.plot(lambda t: K * t ** 2, x_range=[-1.5, 2.2], color=WRONG, stroke_width=W_CURVE)
        no = Cross(para, stroke_color=WRONG, stroke_width=5, scale_factor=0.4)
        # 1005.46 "the graph is not this"
        self.cue(6.06, 6.76, Create(para))
        # 1006.20 "this."
        self.cue(6.80, 7.40, Create(no))
        # 1007.40 "The graph is what?"
        self.cue(8.00, 8.50, FadeOut(para), FadeOut(no))

        # The refined graph: three pieces with common endpoints (continuous at t=0 and t=t_G)
        c0 = ax.plot(lambda t: 0, x_range=[-1.5, 0], color=INK, stroke_width=W_CURVE)
        c1 = ax.plot(lambda t: K * t ** 2, x_range=[0, TG], color=INK, stroke_width=W_CURVE)
        c2 = ax.plot(lambda t: SG, x_range=[TG, 4.0], color=INK, stroke_width=W_CURVE)
        hl = dict(color=BUILD, scale_factor=1.06)
        # 1008.96 "The distance is 0 until t equals 0"
        self.cue(9.56, 11.56, Create(c0), Indicate(row1, **hl))
        # 1012.10 "Then the distance that falls increases up till the time the object hits the ground"
        self.cue(12.70, 16.70, Create(c1), Indicate(row2, **hl))
        tick_g = Line(ax.c2p(TG, 0) + DOWN * 0.07, ax.c2p(TG, 0) + UP * 0.07, color=MUTED, stroke_width=W_AXIS)
        g_guide = guide(ax.c2p(TG, 0), ax.c2p(TG, SG))
        lg = formula("t_G", size=F_LABEL).next_to(ax.c2p(TG, 0), DOWN, buff=0.15)
        # 1016.20 "hits the ground"
        self.cue(16.80, 17.80, Create(g_guide), FadeIn(tick_g), FadeIn(lg))
        # 1017.50 "and then it levels off like this"
        self.cue(18.10, 19.60, Create(c2), Indicate(row3, **hl))

        # ---- Aside: 1:1 in the falling strip, not 1:1 after impact ----
        # 1024.44 "this curve here"
        self.cue(25.04, 26.04, Indicate(c1, color=BUILD, scale_factor=1.0))
        one = body(r"One-to-one", OBJ2, F_LABEL).move_to(ax.c2p(0.95, 2.25))
        # 1027.10 "one-to-one function"
        self.cue(27.70, 28.70, Write(one))

        T1, T2 = 0.7, 1.35
        v12 = VGroup(*[guide(ax.c2p(t, 0), ax.c2p(t, K * t * t), OBJ2) for t in (T1, T2)])
        h12 = VGroup(*[guide(ax.c2p(t, K * t * t), ax.c2p(0, K * t * t), OBJ2) for t in (T1, T2)])
        l1 = formula("t_1", size=F_LABEL, color=OBJ2).next_to(ax.c2p(T1, 0), DOWN, buff=0.15)
        l2 = formula("t_2", size=F_LABEL, color=OBJ2).next_to(ax.c2p(T2, 0), DOWN, buff=0.15)
        l2.align_to(l1, UP)
        lg.align_to(l1, UP)
        # 1029.84 "pick two different times in this strip"
        self.cue(30.44, 31.64, Create(v12))
        # 1034.28 "two different distances"
        self.cue(34.88, 35.88, Create(h12))
        # 1035.80 "Two different times cannot yield the same distance"
        self.cue(36.40, 37.40, Indicate(h12, color=OBJ2, scale_factor=1.0))
        # 1042.44 "let's call this t1"
        self.cue(43.04, 43.54, FadeIn(l1))
        # 1043.40 "and t2"
        self.cue(44.00, 44.50, FadeIn(l2))

        # 1047.60 "once the thing hits the ground"
        self.cue(48.20, 49.20, Indicate(c2, color=BUILD, scale_factor=1.0))
        notone = body(r"$\times$ Not one-to-one", WRONG, F_LABEL).move_to(ax.c2p(3.15, 2.25))
        # 1049.16 "no longer one-to-one"
        self.cue(49.76, 50.96, Write(notone))

        T3, T4 = 2.75, 3.5
        v34 = VGroup(*[guide(ax.c2p(t, 0), ax.c2p(t, SG), WRONG) for t in (T3, T4)])
        l3 = formula("t_3", size=F_LABEL, color=WRONG).next_to(ax.c2p(T3, 0), DOWN, buff=0.15).align_to(l1, UP)
        l4 = formula("t_4", size=F_LABEL, color=WRONG).next_to(ax.c2p(T4, 0), DOWN, buff=0.15).align_to(l1, UP)
        # 1051.72 "for any two values of t" (t3, t4 written on the board, never spoken)
        self.cue(52.32, 53.72, Create(v34), FadeIn(l3), FadeIn(l4))
        h34 = guide(ax.c2p(TG, SG), ax.c2p(0, SG), WRONG)
        # 1055.60 "same s value"
        self.cue(56.20, 57.20, Create(h34))
        # 1063.08 "what t is"
        self.cue(63.68, 64.68, Indicate(VGroup(v34, l3, l4), color=WRONG, scale_factor=1.05))
        lsg = formula("16t_G^2", size=F_LABEL).next_to(ax.c2p(0, SG), LEFT, buff=0.2)
        # 1065.66 "16t sub g squared"
        self.cue(66.26, 67.46, Write(lsg), Indicate(val3, **hl))

        # 1068.32 "Now, that was just an aside."
        aside = VGroup(one, notone, v12, h12, l1, l2, v34, l3, l4, h34)
        self.cue(68.92, 69.42, FadeOut(aside))

        # ---- Why interval domains (spoken only: illustration) ----
        band = Line(ax.c2p(0, 0), ax.c2p(3.8, 0), color=OBJ1, stroke_width=8)
        ends = VGroup(point(ax.c2p(0, 0), OBJ1), point(ax.c2p(3.8, 0), OBJ1))
        # 1081.82 "over some time interval"
        self.cue(82.42, 83.62, Create(band), FadeIn(ends))
        # 1085.86 "for one hour"
        self.cue(86.46, 87.46, Indicate(VGroup(band, ends), color=OBJ1, scale_factor=1.0))
        dom = body(r"Domain: a connected interval", OBJ1).move_to(np.array([ax.x_axis.get_center()[0], -2.8, 0]))
        # 1100.74 "a connected interval"
        self.cue(101.34, 102.84, Write(dom))

        self.head = prev.head
        self.keep = SimpleNamespace(band=band, dom=dom)
        self.until(DURATION)
