"""
Lecture 2, sequence 17 - Neighborhood of x = c: an (open) interval which contains c "inside".
Board 3 (top-left photo of work/boards/board3-1.png, right half, upper part): "Neighborhood of x=c",
"(open) Interval which contains c "inside"" ("open" in parentheses, added later), and a small
number line with c between two endpoints (endpoint labels only partly legible: not reproduced).
Source: work/audio.mp3, [1292.30 s, 1388.46 s], target duration 96.16 s.
Times below are local: t_local = t_abs - 1292.30 (faster-whisper word timestamps, work/timestamps.json).

local  | abs      | spoken cue                                                   | visual action
  0.00 | 1292.30  | "Now, a companion to interval"                               | FadeOut seg11 board (title kept)
  6.98 | 1299.28  | "something called a neighborhood"                            | title "Intervals" -> "Neighborhood"
 15.56 | 1307.86  | "a neighborhood of x equals c"                               | Write title " of x = c"
 17.46 | 1309.76  | "simply an interval"                                         | Write "Interval"
 18.58 | 1310.88  | "which contains c"                                           | Write "which contains c"
 20.30 | 1312.60  | "inside."                                                    | Write ""inside""
 22.16 | 1314.46  | "You want c to be inside the interval."                      | Create gold box
 27.08 | 1319.38  | "pick any interval"                                          | Create number line
 28.72 | 1321.02  | "which has c inside"                                         | tick, dot and label c
 31.34 | 1323.64  | "from this point"                                            | left endpoint tick
 32.42 | 1324.72  | "to this point."                                             | right endpoint tick
 32.86 | 1325.16  | "This would be called a neighborhood of c."                  | Create blue stretch             [ILLUSTRATION]
 41.00 | 1333.30  | "I've drawn this as an open interval."                       | Write "(open)"; hollow endpoint dots [ILLUSTRATION]
 45.72 | 1338.02  | "we really want c to be inside the interval"                 | Indicate c, then "inside"
 51.14 | 1343.44  | "where c is one of the endpoints"                            | Indicate the two hollow dots (red)
 62.02 | 1354.32  | "just before we get to a certain point"                      | arrow towards c from the left   [ILLUSTRATION]
 64.96 | 1357.26  | "and just after we leave that point"                         | arrow away from c to the right  [ILLUSTRATION]
 69.70 | 1362.00  | "the very end of our interval, we have no information"       | Indicate both endpoints
 74.58 | 1366.88  | "if that point is the left end point"                        | Indicate left endpoint
 79.38 | 1371.68  | "If it's the right end point"                                | Indicate right endpoint
 87.26 | 1379.56  | "defined to be an open interval"                             | Indicate "(open) Interval"
 91.10 | 1383.40  | "which contains c"                                           | Indicate "contains c"
 94.22 | 1386.52  | "c is in the interior here"                                  | Indicate c inside the stretch
 96.16 | 1388.46  | (start of segment 13: "By the way, in many cases...")        | end

Off-board (to report): the blue stretch between the endpoints, the hollow endpoint dots (key of seg10),
the dot at c, the two short orange arrows "just before / just after" (spoken only).

Revised after review (2026-12-24); this overrides the table above:
- definition and number line are centred on the screen (c at the centre).
"""

import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "assets"))
from manim import *
from charte import *

T0 = 1292.30      # absolute start of the sequence in audio.mp3
DURATION = 96.16  # 1388.46 - 1292.30


def filled(position):
    """Extremite incluse : point plein (meme style que seg10)."""
    return Dot(position, radius=0.09, color=OBJ1)


def hollow(position):
    """Extremite exclue : rond creux (meme style que seg10)."""
    return Circle(radius=0.1, color=OBJ1, stroke_width=3,
                  fill_color=BLACK, fill_opacity=1).move_to(position)


class Lecture02Seg12(Scene):
    def until(self, t):
        """Attend jusqu'au temps local t (s), cale sur la table des reperes."""
        dt = t - self.renderer.time
        if dt > 1 / 60:
            self.wait(dt)

    def cue(self, start, end, *anims):
        self.until(start)
        self.play(*anims, run_time=end - start)

    def construct(self):
        # ---- Final state of seg11 ----
        prev = final_state(__file__, 11)
        self.add(*prev.mobjects)
        old_head = prev.head
        hl = dict(color=BUILD, scale_factor=1.08)

        # 1292.30 "Now, a companion to interval"
        self.cue(0.00, 1.00, *[FadeOut(m) for m in others(self, old_head)])

        # ---- Title ----
        head = Tex("Neighborhood", r" of $x=c$", font_size=F_TITLE, color=GOLD_T).to_edge(UP, buff=0.4)
        # 1299.28 "something called a neighborhood"
        self.cue(6.98, 7.98, ReplacementTransform(old_head, head[0]))
        # 1307.86 "a neighborhood of x equals c"
        self.cue(15.56, 16.86, Write(head[1]))

        # ---- Definition (board wording) ----
        dfn = Tex("(open) ", "Interval", " which", r" contains $c$", r" ``inside''", font_size=F_MAIN, color=INK)
        dfn.move_to(np.array([0, 2.0, 0]))
        box = boxed(dfn)
        # 1309.76 "simply an interval"
        self.cue(17.46, 18.58, Write(dfn[1]))
        # 1310.88 "which contains c"
        self.cue(18.58, 20.30, Write(dfn[2:4]))
        # 1312.60 "inside."
        self.cue(20.30, 21.26, Write(dfn[4]))
        # 1314.46 "You want c to be inside the interval."
        self.cue(22.16, 23.74, Create(box))

        # ---- Number line with c inside ----
        YN = 0.2
        XL, XR = -3.4, 3.4
        XA, XC, XB = -1.6, 0.0, 2.5
        A, C, B = (np.array([x, YN, 0]) for x in (XA, XC, XB))
        nl = Line(np.array([XL, YN, 0]), np.array([XR, YN, 0]), color=MUTED, stroke_width=W_AXIS)
        tk = lambda p: Line(p + DOWN * 0.1, p + UP * 0.1, color=MUTED, stroke_width=W_AXIS)
        tC, tA, tB = tk(C), tk(A), tk(B)
        cdot = point(C, INK).scale(1.3)
        lc = formula("c", size=F_LABEL).next_to(C, DOWN, buff=0.2)
        # 1319.38 "pick any interval"
        self.cue(27.08, 28.28, Create(nl))
        # 1321.02 "which has c inside"
        self.cue(28.72, 29.72, FadeIn(tC), FadeIn(cdot, scale=1.5), Write(lc))
        # 1323.64 "from this point"
        self.cue(31.34, 31.84, FadeIn(tA))
        # 1324.72 "to this point."
        self.cue(32.42, 32.86, FadeIn(tB))
        stretch = Line(A, B, color=OBJ1, stroke_width=8)
        # 1325.16 "This would be called a neighborhood of c."
        self.cue(32.86, 34.56, Create(stretch))
        self.bring_to_front(cdot)
        self.cue(34.56, 35.56, Indicate(head[0], color=GOLD_T, scale_factor=1.06))

        hA, hB2 = hollow(A), hollow(B)
        # 1333.30 "as an open interval"
        self.cue(41.00, 42.28, Write(dfn[0]), FadeIn(hA, scale=1.5), FadeIn(hB2, scale=1.5))

        # 1338.02 "we really want c to be inside"
        self.cue(45.72, 46.72, Indicate(VGroup(cdot, lc), **hl))
        self.cue(46.78, 47.78, Indicate(dfn[4], **hl))
        # 1343.44 "where c is one of the endpoints"
        self.cue(51.14, 52.64, Indicate(hA, color=WRONG, scale_factor=1.6),
                 Indicate(hB2, color=WRONG, scale_factor=1.6))

        # ---- Just before / just after (spoken only) ----
        YA = YN + 0.4
        before = Arrow(np.array([XC - 1.05, YA, 0]), np.array([XC - 0.05, YA, 0]), color=BUILD,
                       stroke_width=3, buff=0.05, max_tip_length_to_length_ratio=0.2)
        after = Arrow(np.array([XC + 0.05, YA, 0]), np.array([XC + 1.05, YA, 0]), color=BUILD,
                      stroke_width=3, buff=0.05, max_tip_length_to_length_ratio=0.2)
        # 1354.32 "just before we get to a certain point"
        self.cue(62.02, 63.06, GrowArrow(before))
        # 1357.26 "and just after we leave that point"
        self.cue(64.96, 66.12, GrowArrow(after))

        # 1362.00 "the very end of our interval, we have no information"
        self.cue(69.70, 71.14, Indicate(hA, color=WRONG, scale_factor=1.6),
                 Indicate(hB2, color=WRONG, scale_factor=1.6))
        # 1366.88 "if that point is the left end point"
        self.cue(74.58, 75.58, Indicate(hA, color=WRONG, scale_factor=1.6))
        # 1371.68 "If it's the right end point"
        self.cue(79.38, 80.38, Indicate(hB2, color=WRONG, scale_factor=1.6))

        # 1379.56 "defined to be an open interval"
        self.cue(87.26, 88.36, Indicate(dfn[0:2], **hl))
        # 1383.40 "which contains c"
        self.cue(91.10, 92.00, Indicate(dfn[3], **hl))
        # 1386.52 "c is in the interior here"
        self.cue(94.22, 95.32, Indicate(VGroup(cdot, lc), **hl))

        self.head = head
        self.keep = SimpleNamespace(before=before, after=after, tB=tB, stretch=stretch, hA=hA, hB=hB2, cdot=cdot,
                                    lc=lc, A=A, C=C)
        self.until(DURATION)
