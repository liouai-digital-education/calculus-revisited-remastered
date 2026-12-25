"""
Lecture 2, sequence 15 - Intervals: open, closed, half-open; why intervals matter.
Board 3 (top-left quadrant of work/boards/board3-1.png): "Intervals", {x: a<x<b} = (a,b),
{x: a<=x<=b} = [a,b], a number line marked a, b, {x: a<=x<b} = [a,b).
Source: work/audio.mp3, [1108.00 s, 1237.20 s], target duration 129.20 s.
Times below are local: t_local = t_abs - 1108.00 (faster-whisper word timestamps, work/timestamps.json).

local  | abs      | spoken cue                                                   | visual action
  0.00 | 1108.00  | "In other words, a very special type of domain"              | final state of seg09 on screen
  2.20 | 1110.20  | "domain"                                                     | Indicate "Domain: a connected interval"
  4.90 | 1112.90  | "functions of a real variable"                               | Indicate title
  6.58 | 1114.58  | "They are called"                                            | FadeOut seg09 content (blue segment kept)
  7.30 | 1115.30  | "intervals."                                                 | title -> "Intervals", blue segment moves to number line
  8.68 | 1116.68  | "Written as sets"                                            | Create number line (gray) and ticks
 13.48 | 1121.48  | "The set of all x"                                           | Write "{x:"
 15.68 | 1123.68  | "which are greater than a"                                   | Write "a<x"
 19.40 | 1127.40  | "and less than b"                                            | Write "<b}"
 21.62 | 1129.62  | "that's called the open interval"                            | FadeIn caption "Open interval"     [spoken, not on board]
 24.52 | 1132.52  | "It's written this way"                                      | Write "= (a,b)"
 26.38 | 1134.38  | "with parentheses"                                           | Indicate (a,b), gold box
 27.90 | 1135.90  | "The set of all elements"                                    | Write "{x:"
 30.10 | 1138.10  | "less than a, less than b and greater than a"                | Write "a<=x", "<=b}"
 33.16 | 1141.16  | "inclusively"                                                | Indicate the two <= signs
 36.62 | 1144.62  | "the closed interval"                                        | FadeIn caption "Closed interval"   [spoken, not on board]
 39.02 | 1147.02  | "And it's written this way."                                 | Write "= [a,b]", gold box
 40.58 | 1148.58  | "pictorially, you can't tell these apart"                    | Indicate the blue stretch
 44.36 | 1152.36  | "if this is a"                                               | FadeIn label a
 45.86 | 1153.86  | "and this is b"                                              | FadeIn label b
 47.84 | 1155.84  | "both of these pictorially are what?"                        | Indicate both set notations
 53.00 | 1161.00  | "it's this stretch"                                          | Indicate the blue stretch
 55.48 | 1163.48  | "the endpoints a and b are included"                         | filled dots at a, b                [ILLUSTRATION]
 60.06 | 1168.06  | "the endpoints are excluded"                                 | dots become hollow                 [ILLUSTRATION]
 62.70 | 1170.70  | "They're included in the closed interval"                    | filled dots, Indicate [a,b]        [ILLUSTRATION]
 65.40 | 1173.40  | "They're excluded in the open interval"                      | hollow dots, Indicate (a,b)        [ILLUSTRATION]
 68.74 | 1176.74  | "a point has no thickness"                                   | FadeOut dots (plain stretch again)
 73.16 | 1181.16  | "just by looking at the figure"                              | Indicate the blue stretch
 76.30 | 1184.30  | "unless we draw in the appropriate diagram this way"         | FadeIn key: filled = included, hollow = excluded [ILLUSTRATION]
 81.90 | 1189.90  | "half open and half closed"                                  | -
 88.96 | 1196.96  | "the left endpoint"                                          | filled dot at a                    [ILLUSTRATION]
 90.32 | 1198.32  | "but excluding the right endpoint"                           | hollow dot at b                    [ILLUSTRATION]
 94.02 | 1202.02  | "something like this?"                                       | Indicate stretch with its dots
 96.44 | 1204.44  | "we would have written"                                      | Write "{x: a<=x<b}"
 97.34 | 1205.34  | "the half open, half closed interval"                        | FadeIn caption "Half open, half closed" [spoken, not on board]
 99.96 | 1207.96  | "this particular way"                                        | Write "= [a,b)", gold box
102.18 | 1210.18  | "this is all notation"                                       | Indicate the three notations
114.08 | 1222.08  | "the things called intervals"                                | Indicate title
121.06 | 1229.06  | "input is usually defined on some continuous interval"       | Write caption "Input: usually a continuous interval" [spoken, not on board]
124.26 | 1232.26  | "some continuous interval"                                   | Indicate the blue stretch
126.88 | 1234.88  | "from such and such"                                         | Indicate dot a
127.70 | 1235.70  | "to such and such"                                           | Indicate dot b
128.60 | 1236.60  | (end of the sentence)                                        | FadeOut the input caption
129.20 | 1237.20  | (start of segment 11: "Now, by the way, again notice...")    | end

Off-board (to report): captions "Open interval", "Closed interval", "Half open, half closed",
"Input: usually a continuous interval"; all filled/hollow endpoint dots and the key. On the board the
number line has only ticks a and b. The blue stretch comes from seg09 (bridge).

Revised after review (2026-12-24); this overrides the table above:
- the whole board (formulas with captions, number line) is centred on the screen.
"""

import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "assets"))
from manim import *
from charte import *

T0 = 1108.00       # absolute start of the sequence in audio.mp3
DURATION = 129.20  # 1237.20 - 1108.00


def filled(position):
    """Extremite incluse : point plein (un peu plus gros que DOT_R pour depasser le trait epais)."""
    return Dot(position, radius=0.09, color=OBJ1)


def hollow(position):
    """Extremite exclue : rond creux (bord bleu, interieur noir)."""
    return Circle(radius=0.1, color=OBJ1, stroke_width=3,
                  fill_color=BLACK, fill_opacity=1).move_to(position)


class Lecture02Seg10(Scene):
    def until(self, t):
        """Attend jusqu'au temps local t (s), cale sur la table des reperes."""
        dt = t - self.renderer.time
        if dt > 1 / 60:
            self.wait(dt)

    def cue(self, start, end, *anims):
        self.until(start)
        self.play(*anims, run_time=end - start)

    def construct(self):
        # ---- Final state of seg09 ----
        prev = final_state(__file__, 9)
        self.add(*prev.mobjects)
        head5, band, dom = prev.head, prev.keep.band, prev.keep.dom

        hl = dict(color=BUILD, scale_factor=1.08)
        # 1110.20 "domain"
        self.cue(2.20, 3.20, Indicate(dom, color=OBJ1, scale_factor=1.05))
        # 1112.90 "functions of a real variable"
        self.cue(4.90, 5.90, Indicate(head5, color=GOLD_T, scale_factor=1.05))

        # ---- Bridge: the domain segment becomes the interval on a number line ----
        XL, XR, YL = -2.3, 2.3, -0.15           # number line (centred)
        XA, XB = -1.3, 1.3                       # a, b
        A, B = np.array([XA, YL, 0]), np.array([XB, YL, 0])
        head = title("Intervals")
        band2 = Line(A, B, color=OBJ1, stroke_width=8)
        nline = Line(np.array([XL, YL, 0]), np.array([XR, YL, 0]), color=MUTED, stroke_width=W_AXIS)
        ticks = VGroup(*[Line(p + DOWN * 0.1, p + UP * 0.1, color=MUTED, stroke_width=W_AXIS) for p in (A, B)])
        # 1114.58 "They are called"
        self.cue(6.58, 7.28, *[FadeOut(m) for m in others(self, head5, band)])
        # 1115.30 "intervals."
        self.cue(7.30, 8.60, FadeTransform(head5, head), Transform(band, band2))
        # 1116.68 "Written as sets"
        self.cue(8.68, 9.88, Create(nline), FadeIn(ticks))
        self.bring_to_front(band)

        # ---- Open interval ----
        XF = -4.05                              # left edge of the formulas (formula + caption centred)
        XC = 1.15                               # left edge of the captions
        d1 = formula(r"\{x:", r"a<x", r"<b\}", "=", "(a,b)", size=F_MAIN)
        d1.move_to(np.array([0, 2.1, 0])).align_to(np.array([XF, 0, 0]), LEFT)
        # 1121.48 "The set of all x"
        self.cue(13.48, 14.48, Write(d1[0]))
        # 1123.68 "which are greater than a"
        self.cue(15.68, 16.88, Write(d1[1]))
        # 1127.40 "and less than b"
        self.cue(19.40, 20.30, Write(d1[2]))
        cap1 = body("Open interval", MUTED, F_LABEL)
        cap1.move_to(np.array([0, d1.get_y(), 0])).align_to(np.array([XC, 0, 0]), LEFT)
        # 1129.62 "that's called the open interval"
        self.cue(21.62, 22.12, FadeIn(cap1))
        # 1132.52 "It's written this way"
        self.cue(24.52, 25.72, Write(d1[3:]))
        box1 = boxed(d1)
        # 1134.38 "with parentheses"
        self.cue(26.38, 27.38, Indicate(d1[4], **hl), Create(box1))

        # ---- Closed interval ----
        d2 = formula(r"\{x:", r"a\le x", r"\le b\}", "=", "[a,b]", size=F_MAIN)
        d2.move_to(np.array([0, 0.95, 0])).align_to(np.array([XF, 0, 0]), LEFT)
        # 1135.90 "The set of all elements"
        self.cue(27.90, 28.90, Write(d2[0]))
        # 1138.10 "less than a, less than b and greater than a"
        self.cue(30.10, 32.50, Write(d2[1]), Write(d2[2]))
        # 1141.16 "inclusively"
        self.cue(33.16, 34.16, Indicate(VGroup(d2[1][1], d2[2][0]), **hl))
        cap2 = body("Closed interval", MUTED, F_LABEL)
        cap2.move_to(np.array([0, d2.get_y(), 0])).align_to(np.array([XC, 0, 0]), LEFT)
        # 1144.62 "the closed interval"
        self.cue(36.62, 37.12, FadeIn(cap2))
        box2 = boxed(d2)
        # 1147.02 "And it's written this way."
        self.cue(39.02, 40.02, Write(d2[3:]))
        self.cue(40.02, 40.52, Create(box2))

        # ---- Pictorially: the same stretch ----
        stretch = dict(color=OBJ1, scale_factor=1.0)
        # 1148.58 "pictorially, you can't tell these apart"
        self.cue(40.58, 41.58, Indicate(band, **stretch))
        la = formula("a", size=F_LABEL).next_to(A, DOWN, buff=0.2)
        lb = formula("b", size=F_LABEL).next_to(B, DOWN, buff=0.2).align_to(la, DOWN)
        # 1152.36 "if this is a"
        self.cue(44.36, 44.86, FadeIn(la))
        # 1153.86 "and this is b"
        self.cue(45.86, 46.36, FadeIn(lb))
        # 1155.84 "both of these pictorially are what?"
        self.cue(47.84, 49.04, Indicate(VGroup(d1[:3], d2[:3]), **hl))
        # 1161.00 "it's this stretch"
        self.cue(53.00, 54.00, Indicate(band, **stretch))

        # Endpoints (illustration: the board photo does not show the endpoint marks)
        fA, fB = filled(A), filled(B)
        # 1163.48 "the endpoints a and b are included"
        self.cue(55.48, 56.48, FadeIn(fA, scale=1.5), FadeIn(fB, scale=1.5))
        hA, hB = hollow(A), hollow(B)
        # 1168.06 "the endpoints are excluded"
        self.cue(60.06, 61.06, ReplacementTransform(fA, hA), ReplacementTransform(fB, hB))
        fA, fB = filled(A), filled(B)
        # 1170.70 "They're included in the closed interval"
        self.cue(62.70, 63.70, ReplacementTransform(hA, fA), ReplacementTransform(hB, fB),
                 Indicate(d2[4], **hl))
        hA, hB = hollow(A), hollow(B)
        # 1173.40 "They're excluded in the open interval"
        self.cue(65.40, 66.40, ReplacementTransform(fA, hA), ReplacementTransform(fB, hB),
                 Indicate(d1[4], **hl))
        # 1176.74 "a point has no thickness"
        self.cue(68.74, 69.24, FadeOut(hA), FadeOut(hB))
        # 1181.16 "just by looking at the figure"
        self.cue(73.16, 74.16, Indicate(band, **stretch))

        kf = filled(ORIGIN)
        kh = hollow(ORIGIN)
        kt1 = body("included", MUTED, F_LABEL)
        kt2 = body("excluded", MUTED, F_LABEL)
        key = VGroup(VGroup(kf, kt1).arrange(RIGHT, buff=0.2),
                     VGroup(kh, kt2).arrange(RIGHT, buff=0.2)).arrange(DOWN, aligned_edge=LEFT, buff=0.15)
        key.move_to(np.array([0, YL, 0])).align_to(np.array([XR + 0.4, 0, 0]), LEFT)
        # 1184.30 "unless we draw in the appropriate diagram this way"
        self.cue(76.30, 77.30, FadeIn(key))

        # ---- Half open, half closed ----
        fA, hB = filled(A), hollow(B)
        # 1196.96 "the left endpoint"
        self.cue(88.96, 89.66, FadeIn(fA, scale=1.5))
        # 1198.32 "but excluding the right endpoint"
        self.cue(90.32, 91.02, FadeIn(hB, scale=1.5))
        # 1202.02 "something like this?"
        self.cue(94.02, 95.02, Indicate(VGroup(band, fA, hB), **stretch))
        d3 = formula(r"\{x:", r"a\le x<b\}", "=", "[a,b)", size=F_MAIN)
        d3.move_to(np.array([0, -1.3, 0])).align_to(np.array([XF, 0, 0]), LEFT)
        # 1204.44 "we would have written"
        self.cue(96.44, 97.64, Write(d3[:2]))
        cap3 = body("Half open, half closed", MUTED, F_LABEL)
        cap3.move_to(np.array([0, d3.get_y(), 0])).align_to(np.array([XC, 0, 0]), LEFT)
        # 1205.34 "the half open, half closed interval"
        self.cue(97.64, 98.14, FadeIn(cap3))
        box3 = boxed(d3)
        # 1207.96 "this particular way"
        self.cue(99.96, 100.86, Write(d3[2:]))
        self.cue(100.86, 101.36, Create(box3))

        # ---- Why intervals ----
        # 1210.18 "this is all notation"
        self.cue(102.18, 103.38, Indicate(VGroup(d1, d2, d3), color=GOLD_T, scale_factor=1.04))
        # 1222.08 "the things called intervals"
        self.cue(114.08, 115.08, Indicate(head, color=GOLD_T, scale_factor=1.08))
        inp = body("Input: usually a continuous interval", OBJ1)
        inp.move_to(np.array([0, -2.3, 0]))
        # 1229.06 "input is usually defined on some continuous interval"
        self.cue(121.06, 122.56, Write(inp))
        # 1232.26 "some continuous interval"
        self.cue(124.26, 125.26, Indicate(band, **stretch))
        # 1234.88 "from such and such"
        self.cue(126.88, 127.58, Indicate(fA, color=OBJ1, scale_factor=1.8))
        # 1235.70 "to such and such"
        self.cue(127.70, 128.40, Indicate(hB, color=OBJ1, scale_factor=1.8))
        # 1236.56 end of the sentence: leave the board as written for segment 11
        self.cue(128.60, 129.10, FadeOut(inp))

        self.head = head
        self.keep = SimpleNamespace(picture=VGroup(band, fA, hB), key=key)
        self.until(DURATION)
