"""
Lecture 2, sequence 16 - Membership in intervals: analytic versus geometric; 0 is not in (0,1) but is in [0,1].
Board 3 (top-left quadrant of work/boards/board3-1.png, lower part): "1/2 in (0,1)", "0 < 1/2 < 1",
a number line marked 0, 1/2, 1, "0 not in (0,1)", "0 in [0,1]".
Source: work/audio.mp3, [1237.20 s, 1292.30 s], target duration 55.10 s.
Times below are local: t_local = t_abs - 1237.20 (faster-whisper word timestamps, work/timestamps.json).

local  | abs      | spoken cue                                                   | visual action
  0.00 | 1237.20  | "Now, by the way, again notice"                              | final state of seg10 on screen
  2.28 | 1239.48  | "the picture"                                                | Indicate the a-b stretch with its dots
  7.00 | 1244.20  | "one-half"                                                   | Write "1/2"
  8.00 | 1245.20  | "in the open interval from 0 to 1"                           | Write "in (0,1)"
 12.76 | 1249.96  | "since one-half"                                             | Write "1/2" (second line)
 13.96 | 1251.16  | "is greater than 0"                                          | Write "0 <"
 15.00 | 1252.20  | "but less than 1"                                            | Write "< 1"
 16.60 | 1253.80  | "by definition one-half is in this interval"                 | Indicate "1/2 in (0,1)"
 19.64 | 1256.84  | "by use of a picture"                                        | Create number line, ticks; labels 0, 1/2, 1
 22.62 | 1259.82  | "to visualize"                                               | Create blue stretch 0 to 1            [ILLUSTRATION]
 25.56 | 1262.76  | "when one-half is in"                                        | FadeIn dot at 1/2                     [ILLUSTRATION]
 26.70 | 1263.90  | "this particular interval"                                   | Indicate stretch with the dot
 30.54 | 1267.74  | "does 0 belong to this interval?"                            | Indicate label 0 and its tick
 33.74 | 1270.94  | "open and closed"                                            | Indicate (a,b) and [a,b]
 35.10 | 1272.30  | "point versus dot"                                           | Indicate the included/excluded key
 37.38 | 1274.58  | "0 does not belong"                                          | Write "0 not in (0,1)" (red symbol)
 39.44 | 1276.64  | "the open interval from 0 to 1"                              | hollow dots at 0 and 1                [ILLUSTRATION]
 44.18 | 1281.38  | "to the closed interval"                                     | Write "0 in [0,1]"
 45.24 | 1282.44  | "from 0 to 1"                                                | dots become filled                    [ILLUSTRATION]
 47.46 | 1284.66  | "the basic difference between these two?"                    | Indicate (0,1) and [0,1]
 49.40 | 1286.60  | "In this one, the endpoints are not included."               | hollow dots, Indicate "0 not in (0,1)"
 51.92 | 1289.12  | "In this one, the endpoints are included."                   | filled dots, Indicate "0 in [0,1]"
 55.10 | 1292.30  | (start of segment 12: "Now, a companion to interval...")     | end

Off-board (to report): the blue stretch from 0 to 1, the dot at 1/2, the hollow/filled endpoint dots
(same key as seg10). On the board the number line has only the ticks 0, 1/2, 1.

Revised after review (2026-12-24); this overrides the table above:
- the seg10 board is erased at 5.0 and the new example is centred;
- the included / excluded key comes back at 33.7 ("open and closed").
"""

import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "assets"))
from manim import *
from charte import *

T0 = 1237.20      # absolute start of the sequence in audio.mp3
DURATION = 55.10  # 1292.30 - 1237.20


def filled(position):
    """Extremite incluse : point plein (meme style que seg10)."""
    return Dot(position, radius=0.09, color=OBJ1)


def hollow(position):
    """Extremite exclue : rond creux (meme style que seg10)."""
    return Circle(radius=0.1, color=OBJ1, stroke_width=3,
                  fill_color=BLACK, fill_opacity=1).move_to(position)


class Lecture02Seg11(Scene):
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
        head, key = prev.head, prev.keep.key.copy()
        YL = -0.15

        hl = dict(color=BUILD, scale_factor=1.08)
        stretch = dict(color=OBJ1, scale_factor=1.0)

        # ---- Centred column (board order, top to bottom) ----
        m1 = formula(r"\frac{1}{2}", r"\in", "(0,1)", size=F_MAIN).move_to(np.array([0, 2.1, 0]))
        m2 = formula("0<", r"\frac{1}{2}", "<1", size=F_MAIN).move_to(np.array([0, 0.95, 0]))

        # 1239.48 "the picture"
        self.cue(2.28, 3.28, Indicate(prev.keep.picture, **stretch))
        # the interval board leaves before the new example
        self.cue(5.00, 5.50, *[FadeOut(m) for m in others(self, head)])
        # 1244.20 "one-half"
        self.cue(7.00, 7.70, Write(m1[0]))
        # 1245.20 "in the open interval from 0 to 1"
        self.cue(8.00, 9.40, Write(m1[1:]))
        # 1249.96 "since one-half"
        self.cue(12.76, 13.46, Write(m2[1]))
        # 1251.16 "is greater than 0"
        self.cue(13.96, 14.76, Write(m2[0]))
        # 1252.20 "but less than 1"
        self.cue(15.00, 15.80, Write(m2[2]))
        # 1253.80 "by definition one-half is in this interval"
        self.cue(16.60, 17.60, Indicate(m1, **hl))

        # ---- The picture: number line 0, 1/2, 1 ----
        X0, X1 = -1.7, 1.7
        P0, PH, P1 = (np.array([x, YL, 0]) for x in (X0, (X0 + X1) / 2, X1))
        rline = Line(np.array([-2.5, YL, 0]), np.array([2.5, YL, 0]), color=MUTED, stroke_width=W_AXIS)
        rticks = VGroup(*[Line(p + DOWN * 0.1, p + UP * 0.1, color=MUTED, stroke_width=W_AXIS)
                          for p in (P0, PH, P1)])
        l0 = formula("0", size=F_LABEL).next_to(P0, DOWN, buff=0.2)
        lh = formula(r"\frac{1}{2}", size=F_LABEL).next_to(PH, DOWN, buff=0.2)
        l1 = formula("1", size=F_LABEL).next_to(P1, DOWN, buff=0.2)
        # 1256.84 "by use of a picture"
        self.cue(19.64, 20.84, Create(rline), FadeIn(rticks))
        self.cue(20.84, 21.34, FadeIn(VGroup(l0, lh, l1)))
        rband = Line(P0, P1, color=OBJ1, stroke_width=8)
        # 1259.82 "to visualize"
        self.cue(22.62, 23.82, Create(rband))
        half = point(PH, INK).scale(1.3)
        # 1262.76 "when one-half is in"
        self.cue(25.56, 26.16, FadeIn(half, scale=1.5))
        # 1263.90 "this particular interval"
        self.cue(26.70, 27.70, Indicate(VGroup(rband, half), **stretch))

        # ---- Does 0 belong to this interval? ----
        # 1267.74 "does 0 belong to this interval?"
        self.cue(30.54, 31.54, Indicate(VGroup(l0, rticks[0]), **hl))
        # 1270.94 "open and closed"
        key.align_to(np.array([3.0, 0, 0]), LEFT)
        self.cue(33.74, 34.24, FadeIn(key))
        # 1272.30 "point versus dot"
        self.cue(35.10, 36.10, Indicate(key, color=OBJ1, scale_factor=1.06))

        m3 = formula("0", r"\notin", "(0,1)", size=F_MAIN)
        m3[1].set_color(WRONG)
        m3.move_to(np.array([0, -1.6, 0]))
        m4 = formula("0", r"\in", "[0,1]", size=F_MAIN)
        m4.move_to(np.array([0, -2.4, 0]))
        m4.shift(RIGHT * (m3[0].get_left()[0] - m4[0].get_left()[0]))
        # 1274.58 "0 does not belong"
        self.cue(37.38, 38.78, Write(m3))
        h0, h1 = hollow(P0), hollow(P1)
        # 1276.64 "the open interval from 0 to 1"
        self.cue(39.44, 40.14, FadeIn(h0, scale=1.5), FadeIn(h1, scale=1.5))
        # 1281.38 "to the closed interval"
        self.cue(44.18, 45.18, Write(m4))
        f0, f1 = filled(P0), filled(P1)
        # 1282.44 "from 0 to 1"
        self.cue(45.24, 45.94, ReplacementTransform(h0, f0), ReplacementTransform(h1, f1))
        # 1284.66 "the basic difference between these two?"
        self.cue(47.46, 48.46, Indicate(VGroup(m3[2], m4[2]), **hl))
        h0, h1 = hollow(P0), hollow(P1)
        # 1286.60 "In this one, the endpoints are not included."
        self.cue(49.40, 50.40, ReplacementTransform(f0, h0), ReplacementTransform(f1, h1),
                 Indicate(m3, **hl))
        f0, f1 = filled(P0), filled(P1)
        # 1289.12 "In this one, the endpoints are included."
        self.cue(51.92, 52.92, ReplacementTransform(h0, f0), ReplacementTransform(h1, f1),
                 Indicate(m4, **hl))

        self.head = head
        self.until(DURATION)
