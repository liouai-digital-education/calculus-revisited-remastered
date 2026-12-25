"""
Lecture 2, sequence 18 - Symmetric neighborhood (c - h, c + h).
Board 3 (top-left photo of work/boards/board3-1.png, right half, lower part): "Symmetric (c-h, c+h)
Neighborhood", and a graph: axes y, x, an increasing convex curve y = f(x), horizontal lines from the
y-axis to the curve at L+h, L, L-h, and a bracketed interval ( c ) on the x-axis.
Source: work/audio.mp3, [1388.46 s, 1487.06 s], target duration 98.60 s.
Times below are local: t_local = t_abs - 1388.46 (faster-whisper word timestamps, work/timestamps.json).

local  | abs      | spoken cue                                                   | visual action
  0.00 | 1388.46  | "By the way, in many cases"                                  | FadeOut the two orange arrows (seg12)
  7.00 | 1395.46  | "what we call a symmetric neighborhood"                      | Write "Symmetric neighborhood"
  9.40 | 1397.86  | "if c is in the middle"                                      | right endpoint slides: stretch centred on c
 14.90 | 1403.36  | "But if c happens to be in the middle"                       | Indicate c
 17.76 | 1406.22  | "that's called a symmetric neighborhood"                     | Indicate "Symmetric neighborhood"
 22.94 | 1411.40  | "Pick some definite distance h"                              | braces h on both sides of c   [ILLUSTRATION]
 27.80 | 1416.26  | "You write down c minus h"                                   | Write "(c-h,"
 29.94 | 1418.40  | "to c plus h"                                                | Write "c+h)"
 31.60 | 1420.06  | "that puts c right in the middle"                            | labels c-h, c+h under the endpoints
 33.44 | 1421.90  | "of this particular interval"                                | Create gold box (key result)
 41.80 | 1430.26  | "For example, in this particular graph"                      | Create axes y, x
 42.86 | 1431.32  | "graph that I've drawn"                                      | Create curve, label y = f(x)
 45.24 | 1433.70  | "at this particular point"                                   | line at L (y-axis to curve), label L
 46.62 | 1435.08  | "I've marked off equal intervals on both sides of L"         | lines at L+h, L-h, labels
 48.44 | 1436.90  | "on both sides of L"                                         | Indicate L+h, L-h labels
 51.10 | 1439.56  | "when I come down here"                                      | dashed projections to the x-axis, c [ILLUSTRATION: projections]
 52.52 | 1440.98  | "they do not project"                                        | projected interval ( c ) on the x-axis
 53.54 | 1442.00  | "onto equal intervals"                                       | brace c-side left                [ILLUSTRATION]
 54.82 | 1443.28  | "on either side of c"                                        | brace c-side right               [ILLUSTRATION]
 58.62 | 1447.08  | "if this had been a straight line"                           | straight line through (c, L)     [ILLUSTRATION]
 59.86 | 1448.32  | "straight line."                                             | its (equal) projections, dashed  [ILLUSTRATION]
 62.66 | 1451.12  | "we say, well"                                               | FadeOut straight line
 68.46 | 1456.92  | "this is non-symmetric"                                      | Indicate both braces
 70.80 | 1459.26  | "take the smaller of these two widths"                       | Indicate right (smaller) brace
 71.72 | 1460.18  | "widths and see"                                             | left brace -> mirror of right    [ILLUSTRATION]
 72.96 | 1461.42  | "see what happens in the symmetric part"                     | green symmetric part on x-axis   [ILLUSTRATION]
 77.86 | 1466.32  | "we can always make it symmetric"                            | Indicate key result
 84.04 | 1472.50  | "But why are we interested in neighborhoods"                 | FadeOut braces h; Indicate title
 93.06 | 1481.52  | "a particular point c"                                       | Indicate c (number line)
 95.16 | 1483.62  | "just before"                                                | arrow towards c from the left (as seg12)
 96.78 | 1485.24  | "and what's happening just after"                            | arrow away from c to the right (as seg12)
 98.60 | 1487.06  | (start of segment 14: "The next important concept...")      | end

Off-board (to report): the braces h on the number line; the dashed vertical projections onto the
x-axis (only gestured: "when I come down here"); the braces of unequal widths on the x-axis; the
straight line through (c, L) (spoken only); the mirrored smaller width and the green symmetric part
(spoken only). The curve is schematic: f(x) = 0.35 + 0.022 x^3, c = 3.6, L = f(c), h = 0.7;
the projections are computed exactly, x = f^-1(L -/+ h).

Revised after review (2026-12-24); this overrides the table above:
- the braces stand under the intervals (number line and x-axis);
- the number line, the definition and (c-h, c+h) are erased at 40.9; the graph is alone and centred;
- the closing "just before / just after" arrows are drawn on the graph, around c.
"""

import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "assets"))
from manim import *
from charte import *

T0 = 1388.46      # absolute start of the sequence in audio.mp3
DURATION = 98.60  # 1487.06 - 1388.46


def hollow(position, color=OBJ1):
    """Extremite exclue : rond creux (meme style que seg10/seg12)."""
    return Circle(radius=0.1, color=color, stroke_width=3,
                  fill_color=BLACK, fill_opacity=1).move_to(position)


class Lecture02Seg13(Scene):
    def until(self, t):
        """Attend jusqu'au temps local t (s), cale sur la table des reperes."""
        dt = t - self.renderer.time
        if dt > 1 / 60:
            self.wait(dt)

    def cue(self, start, end, *anims):
        self.until(start)
        self.play(*anims, run_time=end - start)

    def construct(self):
        # ---- Final state of seg12 ----
        prev = final_state(__file__, 12)
        self.add(*prev.mobjects)
        k = prev.keep
        head, cdot, lc, stretch, hB, tB, A, C = prev.head, k.cdot, k.lc, k.stretch, k.hB, k.tB, k.A, k.C
        XA, XC, YN = A[0], C[0], C[1]

        hl = dict(color=BUILD, scale_factor=1.08)

        # 1388.46 "By the way, in many cases"
        self.cue(0.00, 0.50, FadeOut(k.before), FadeOut(k.after))

        # ---- Key result (below the number line) ----
        k1 = Tex("Symmetric neighborhood", font_size=F_MAIN, color=INK)
        k2 = formula("(c-h,", r"\,c+h)", size=F_MAIN)
        key = VGroup(k1, k2).arrange(DOWN, buff=0.3)
        key.move_to(np.array([0, -2.0, 0]))
        kbox = boxed(key)
        # 1395.46 "what we call a symmetric neighborhood"
        self.cue(7.00, 8.40, Write(k1))

        # 1397.86 "if c is in the middle": the neighborhood becomes symmetric about c
        HW = XC - XA                                   # half-width
        B2 = np.array([XC + HW, YN, 0])
        self.cue(9.40, 10.80, stretch.animate.put_start_and_end_on(A, B2),
                 hB.animate.move_to(B2), tB.animate.move_to(B2))
        self.bring_to_front(cdot)
        # 1403.36 "But if c happens to be in the middle"
        self.cue(14.90, 15.90, Indicate(VGroup(cdot, lc), **hl))
        # 1406.22 "that's called a symmetric neighborhood"
        self.cue(17.76, 18.76, Indicate(k1, **hl))

        # 1411.40 "Pick some definite distance h" (braces: illustration)
        brL = Brace(Line(A, C), DOWN, buff=0.55, color=MUTED)      # under the interval and its labels
        brR = Brace(Line(C, B2), DOWN, buff=0.55, color=MUTED)
        lhL = formula("h", size=F_LABEL).next_to(brL, DOWN, buff=0.08)
        lhR = formula("h", size=F_LABEL).next_to(brR, DOWN, buff=0.08)
        self.cue(22.94, 24.24, LaggedStart(AnimationGroup(GrowFromCenter(brL), FadeIn(lhL)),
                                           AnimationGroup(GrowFromCenter(brR), FadeIn(lhR)), lag_ratio=0.5))

        # 1416.26 "You write down c minus h" / 1418.40 "to c plus h"
        self.cue(27.80, 29.30, Write(k2[0]))
        self.cue(29.94, 30.90, Write(k2[1]))
        lA = formula("c-h", size=F_LABEL).next_to(A, DOWN, buff=0.2).align_to(lc, DOWN)
        lB = formula("c+h", size=F_LABEL).next_to(B2, DOWN, buff=0.2).align_to(lc, DOWN)
        # 1420.06 "that puts c right in the middle"
        self.cue(31.60, 32.60, FadeIn(lA), FadeIn(lB))
        # 1421.90 "of this particular interval"
        self.cue(33.44, 34.64, Create(kbox))

        # ---- Graph (board 3, right half, bottom), alone and centred ----
        self.cue(40.90, 41.50, *[FadeOut(m) for m in others(self, head)])
        f = lambda x: 0.35 + 0.022 * x ** 3          # schematic increasing convex curve
        finv = lambda y: ((y - 0.35) / 0.022) ** (1 / 3)
        c, h = 3.6, 0.7
        L = f(c)
        x1, x2 = finv(L - h), finv(L + h)             # exact projections of L-h and L+h
        ax = axes([-0.4, 5.0, 1], [-0.3, 3.3, 1], 6.6, 4.1, axis_config={"include_ticks": False})
        ax.shift(np.array([-2.6, -1.9, 0]) - ax.c2p(0, 0))
        lx, ly = axis_names(ax)
        curve = ax.plot(f, x_range=[0, 4.6], color=INK, stroke_width=W_CURVE)
        lf = formula("y=f(x)", size=F_LABEL).next_to(ax.c2p(4.6, f(4.6)), RIGHT, buff=0.15)
        # 1430.26 "For example, in this particular graph"
        self.cue(41.80, 42.80, Create(ax), FadeIn(lx), FadeIn(ly))
        # 1431.32 "graph that I've drawn"
        self.cue(42.86, 43.96, Create(curve))
        self.cue(43.98, 44.48, FadeIn(lf))

        hL = guide(ax.c2p(0, L), ax.c2p(c, L))
        hP = guide(ax.c2p(0, L + h), ax.c2p(x2, L + h), BUILD)
        hM = guide(ax.c2p(0, L - h), ax.c2p(x1, L - h), BUILD)
        yL = formula("L", size=F_LABEL).next_to(ax.c2p(0, L), LEFT, buff=0.15)
        yP = formula("L+h", size=F_LABEL).next_to(ax.c2p(0, L + h), LEFT, buff=0.15)
        yM = formula("L-h", size=F_LABEL).next_to(ax.c2p(0, L - h), LEFT, buff=0.15)
        # 1433.70 "at this particular point"
        self.cue(45.24, 46.34, Create(hL), FadeIn(yL))
        # 1435.08 "I've marked off equal intervals on both sides of L"
        self.cue(46.62, 47.92, LaggedStart(AnimationGroup(Create(hP), FadeIn(yP)),
                                           AnimationGroup(Create(hM), FadeIn(yM)), lag_ratio=0.5))
        # 1436.90 "on both sides of L"
        self.cue(48.44, 49.44, Indicate(yP, **hl), Indicate(yM, **hl))

        # 1439.56 "when I come down here" (projections: illustration)
        vL = guide(ax.c2p(c, L), ax.c2p(c, 0))
        vP = guide(ax.c2p(x2, L + h), ax.c2p(x2, 0), BUILD)
        vM = guide(ax.c2p(x1, L - h), ax.c2p(x1, 0), BUILD)
        gC = ax.c2p(c, 0)
        gdot = point(gC, INK).scale(1.3)
        glc = formula("c", size=F_LABEL).next_to(gC, DOWN, buff=0.2)
        self.cue(51.10, 52.50, Create(vM), Create(vL), Create(vP), FadeIn(gdot), FadeIn(glc))
        G1, G2 = ax.c2p(x1, 0), ax.c2p(x2, 0)
        gband = Line(G1, G2, color=OBJ1, stroke_width=8)
        g1, g2 = hollow(G1), hollow(G2)
        # 1440.98 "they do not project"
        self.cue(52.52, 53.50, Create(gband), FadeIn(g1, scale=1.5), FadeIn(g2, scale=1.5))
        self.bring_to_front(gdot)
        # 1442.00 "onto equal intervals" / 1443.28 "on either side of c" (braces: illustration)
        bxL = Brace(Line(G1, gC), DOWN, buff=0.5, color=BUILD)
        bxR = Brace(Line(gC, G2), DOWN, buff=0.5, color=BUILD)
        self.cue(53.54, 54.54, GrowFromCenter(bxL))
        self.cue(54.82, 55.82, GrowFromCenter(bxR))

        # 1447.08 "if this had been a straight line" (illustration)
        m = 1.6                                       # any line through (c, L)
        sline = ax.plot(lambda x: L + m * (x - c), x_range=[c - (h + 0.35) / m, c + (h + 0.35) / m],
                        color=MUTED, stroke_width=3)
        svs = VGroup(*[guide(ax.c2p(c + s * h / m, L + s * h), ax.c2p(c + s * h / m, 0)) for s in (-1, 1)])
        self.cue(58.62, 59.82, Create(sline))
        self.cue(59.86, 60.86, Create(svs))
        # 1451.12 "we say, well"
        self.cue(62.66, 63.16, FadeOut(sline), FadeOut(svs))

        # 1456.92 "this is non-symmetric"
        self.cue(68.46, 69.46, Indicate(bxL, **hl), Indicate(bxR, **hl))
        # 1459.26 "take the smaller of these two widths"
        self.cue(70.80, 71.70, Indicate(bxR, color=OBJ2, scale_factor=1.15))
        d = x2 - c                                    # smaller width (convex increasing f)
        S1 = ax.c2p(c - d, 0)
        bxL2 = Brace(Line(S1, gC), DOWN, buff=0.5, color=OBJ2)
        bxR2 = Brace(Line(gC, G2), DOWN, buff=0.5, color=OBJ2)
        self.cue(71.72, 72.92, ReplacementTransform(bxL, bxL2), ReplacementTransform(bxR, bxR2))
        sym = Line(S1, G2, color=OBJ2, stroke_width=8)
        # 1461.42 "see what happens in the symmetric part"
        self.cue(72.96, 74.46, Create(sym))
        self.bring_to_front(g2, gdot)

        # 1466.32 "we can always make it symmetric"
        self.cue(77.86, 79.36, Indicate(VGroup(sym, bxL2, bxR2), color=OBJ2, scale_factor=1.08))

        # 1472.50 "But why are we interested in neighborhoods"
        self.cue(84.04, 84.54, *[FadeOut(m) for m in (bxL2, bxR2, hP, hM, yP, yM, vP, vM)])
        self.cue(85.28, 86.28, Indicate(head[0], color=GOLD_T, scale_factor=1.06))
        # 1481.52 "a particular point c"
        self.cue(93.06, 94.06, Indicate(VGroup(gdot, glc), **hl))
        arrow = lambda a, b: Arrow(gC + np.array([a, 0.35, 0]), gC + np.array([b, 0.35, 0]), color=BUILD,
                                   stroke_width=3, buff=0.05, max_tip_length_to_length_ratio=0.2)
        before, after = arrow(-1.1, -0.08), arrow(0.08, 1.1)
        # 1483.62 "just before" / 1485.24 "just after"
        self.cue(95.16, 96.16, GrowArrow(before))
        self.cue(96.78, 97.78, GrowArrow(after))

        self.head = head
        self.until(DURATION)
