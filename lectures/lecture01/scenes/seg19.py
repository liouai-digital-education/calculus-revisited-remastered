"""
Sequence 19 -- "Angle between two lines, parallelism, perpendicularity"
(derivation). Source: lecture1_audio.mp3, interval [1525.10s, 1691.12s]
(target duration 166.02s; actual cut duration verified against
manim/lecture1_seg19_audio.mp3 = 166.02s, deviation 0.00s).
Timestamps: faster-whisper segment-level timestamps,
lecture1_whisper_timestamps.json (same file as sequences 1-18).

Start bound (1525.10s) = start of "Namely, the question that might
come up is, can we study the slopes of two different lines very
conveniently in terms of our definition of slope?" -- the explicit
verbal pivot into sequence 19 (immediately following sequence 18's
closing beat "... to get some other interesting results.", which ended
at 1524.66s; excluded from seg18 per its own docstring).

End bound (1691.12s) = end of "Well, again, the textbook will bring
out slopes in more detail." -- the closing beat of the
parallelism/perpendicularity derivation. The very next sentence
(1691.50s, "The next question that we'd like to bring up is, in terms
of a picture is worth a thousand words, is how do you identify the
straight line with an algebraic equation?") is the explicit verbal
pivot toward sequence 20 (equation of a line, Sec 76-78, Board 4,
top-right), so it is deliberately excluded here.

Board reference (lecture1_photos.pdf, page index 1 [0-indexed], the
same board used for sequence 17/18's "slope:" panel -- Board 5).
Inspected at high resolution (6x render + crop). The RIGHT-HAND part of
Board 5 (excluded from seg17/seg18, reproduced here) shows:
  - a small pair of axes (x and y, with arrowheads);
  - two straight lines through two distinct points on the x-axis,
    labeled l1 (steeper, lower-left) and l2 (shallower/tilted the
    other way, lower-right), crossing each other above the x-axis;
  - the angle each line makes with the positive x-axis, marked with
    small arcs near the x-axis and labeled phi1 (u1) and phi2 (u2)
    (handwriting rendered ambiguously as "u1"/"u2" in OCR; confirmed
    as phi1/phi2 by the transcript, e.g. 1546.30s-1553.28s: "the angle
    that l1 makes with the positive x-axis phi1 ... the angle that l2
    makes with the positive x-axis phi2");
  - a small arc marking the angle between l1 and l2 at their
    intersection point (above the x-axis);
  - below the diagram: "m1 = tan phi1 ; m2 = tan phi2";
  - "tan(phi1 - phi2) = (tan phi1 - tan phi2) / (1 + tan phi1 tan phi2)";
  - a boxed final result: "l1 perp l2 <=> m1 m2 = -1" set equal (on
    the board, to the right of the box) to "(m1-m2)/(1+m1 m2)", i.e.
    the same tangent-of-difference formula rewritten in terms of
    slopes m1, m2 instead of phi1, phi2.
This is the board's actual depiction of item 19 in
lecture1_analysis_english.md. The parallelism condition "m1 = m2" is
stated orally (Sec 71: "that means that m1 must equal m2") but is NOT
separately boxed on this board crop (only the perpendicularity
condition is boxed); it is reproduced here as a plain (unboxed)
labeled conclusion, faithful to that asymmetry.

Numeric angles used for the diagram (phi1 = 55 deg, phi2 starting at
130 deg, later animated to 55 deg for the parallel case and to 145 deg
for the perpendicular case) are NOT given numerically on the board or
in the transcript -- the board's diagram is qualitative/schematic, and
the numbers are a Manim-only convenience chosen so that
tan(55)*tan(145) = -1 exactly (a true 90-degree relationship), needed
to animate the *limiting cases* described orally. No spoken or written
numeric value is invented in doing so.

Timing correspondence table (t_local = t_absolute - 1525.10):

start_abs | end_abs | local_start | local_end | spoken cue (verbatim whisper) | visual action
1525.10 | 1532.80 | 0.00   | 7.70   | "Namely, the question that might come up is, can we study the slopes of two different lines very conveniently in terms of our definition of slope?" | Write title "Angle between two lines"
1533.52 | 1534.42 | 8.42   | 9.32   | "And the answer is this."                                                    | Indicate title
1535.28 | 1539.02 | 10.18  | 13.92  | "If we imagine now that our lines are drawn to scale here,"                  | Create x-axis + y-axis
1539.64 | 1541.72 | 14.54  | 16.62  | "and here are two different lines which I'll call l1"                       | Create line l1 + label "l1"
1542.27 | 1546.30 | 17.17  | 21.20  | "and l2, and we'll call the angle that l1 makes with"                       | Create line l2 + label "l2"
1546.30 | 1550.18 | 21.20  | 25.08  | "the positive x-axis phi1, the angle that l2 makes with"                    | Create angle arc phi1 + label
1550.18 | 1553.28 | 25.08  | 28.18  | "the positive x-axis phi2, therefore what?"                                 | Create angle arc phi2 + label
1553.52 | 1556.62 | 28.42  | 31.52  | "m1 is tan phi1, m2 is tan phi2."                                           | Write "m1 = tan phi1 ; m2 = tan phi2"
1556.98 | 1564.56 | 31.88  | 39.46  | "Notice that our formula for the tangent of the difference of two angles, you see, notice that this angle here is what?" | Create angle arc between l1,l2 + "?"
1564.92 | 1567.66 | 39.82  | 42.56  | "Since this angle is the sum of these two, this angle here"                 | Indicate between-angle + both phi arcs
1567.66 | 1573.08 | 42.56  | 47.98  | "is phi2 minus phi1, or the negative of phi1 minus phi2."                   | Write "= phi2-phi1 = -(phi1-phi2)"
1573.74 | 1581.28 | 48.64  | 56.18  | "Should have had this phi2 minus phi1, but since that just changes a sign, that will not have any bearing on the point I want to make, let's continue this way." | Write caption "sign doesn't matter -- use phi1-phi2"
1582.08 | 1589.72 | 56.98  | 64.62  | "Tangent of phi1 minus phi2 is tan phi1 minus tan phi2 over 1 plus tan phi1 tan phi2." | Write tan(phi1-phi2) formula (in tan phi1, tan phi2)
1590.44 | 1597.26 | 65.34  | 72.16  | "On the other hand, by our definitions of m1 and m2, this is m1 minus m2 over 1 plus m1, m2." | Transform formula into tan(phi1-phi2)=(m1-m2)/(1+m1m2)
1600.10 | 1605.90 | 75.00  | 80.80  | "Now this tells me how to find the angle between two lines just in terms of knowing the slope." | Box the formula
1606.54 | 1611.54 | 81.44  | 86.44  | "Two very special interesting cases as extremes suggest themselves right away." | Write caption "Two special cases:"
1612.10 | 1614.94 | 87.00  | 89.84  | "One case is what happens if the lines are parallel."                       | Write sub-caption "1) Parallel lines"
1615.60 | 1624.70 | 90.50  | 99.60  | "If the lines are parallel, you see phi1 equals phi2, in which case phi1 minus phi2 is 0," | Rotate l2 (+angle2+between-angle) until phi2=phi1 (parallel)
1624.70 | 1627.42 | 99.60  | 102.32 | "in which case the tangent of phi1 minus phi2 had better be 0."             | Indicate boxed formula (-> 0)
1628.06 | 1635.46 | 102.96 | 110.36 | "But the only way a fraction can be 0 is for the numerator to be 0, and that means that m1 must equal m2." | Highlight numerator (m1-m2), write "m1 = m2"
1636.10 | 1641.46 | 111.00 | 116.36 | "In other words, in terms of slopes, we can study parallel lines just by equating their slopes." | Write labeled conclusion "l1 || l2  <=>  m1 = m2"
1642.28 | 1648.14 | 117.18 | 123.04 | "A less obvious relationship that's equally important is, how do you measure whether two lines are perpendicular?" | Restore l2 to original angle; write sub-caption "2) Perpendicular lines"
1649.14 | 1653.04 | 124.04 | 127.94 | "The answer is, if they're perpendicular, the angle between them is 90 degrees." | Rotate l2 to make between-angle = 90 deg; label "90 deg"
1653.82 | 1656.76 | 128.72 | 131.66 | "The tangent of 90 degrees is infinity, as we learned."                     | Write "tan 90 deg = infinity"
1657.28 | 1660.84 | 132.18 | 135.74 | "That's equivalent to saying what? That the denominator is 0."              | Indicate denominator (1+m1m2), color red
1662.18 | 1665.18 | 137.08 | 139.68 | "See, the only way a fraction blows up is for the denominator to be 0."     | Write caption "denominator -> 0"
1665.44 | 1669.56 | 140.34 | 144.46 | "But the only way that 1 plus m1, m2 can be 0 is for what?"                 | Write "1 + m1 m2 = 0"
1670.34 | 1675.42 | 145.24 | 150.32 | "m1, m2 to be equal to minus 1, and this gives us the other"                | Write "m1 m2 = -1"
1675.42 | 1686.72 | 150.32 | 161.62 | "very well-known result that in terms of slopes, to study whether two lines are perpendicular, all we need to investigate is whether one slope is the negative reciprocal of the other." | Box final result "l1 perp l2 <=> m1 m2 = -1"
1687.48 | 1691.12 | 162.38 | 166.02 | "Well, again, the textbook will bring out slopes in more detail."           | Indicate boxed result, hold

Revision (style charter, assets/charte.py; timing unchanged): l1/l2 orientations swapped (phi1=125, phi2=55, perpendicular 35 degrees) so that the angle between the lines is phi = phi1 - phi2 > 0; formulas stacked; sign note removed.
"""

import sys
from pathlib import Path

from manim import *
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "assets"))
from charte import *


class Lecture1Seg19(Scene):
    def construct(self):
        # angles in degrees; both axes share the same unit, so angles are true
        PHI1 = 125
        PHI2_START = 55          # phi = phi1 - phi2 = 70
        PHI2_PARALLEL = PHI1
        PHI2_PERP = PHI1 - 90    # 35
        COL = 3.6
        UNIT = 0.8
        A1, A2 = 4.8, 2.2        # x-intercepts of l1 and l2

        ax = axes([0, 7, 1], [-1, 4, 1], 7 * UNIT, 5 * UNIT).move_to([-2.4, 0.2, 0])
        names = VGroup(*axis_names(ax))

        def pt(x, y=0):
            return ax.c2p(x, y)

        def unit_vec(deg):
            a = np.radians(deg)
            return np.array([np.cos(a), np.sin(a), 0.0])

        def make_line(x0, deg, color, y_top=3.4, y_bot=-0.8):
            k = np.tan(np.radians(deg))
            return Line(pt(x0 + y_bot / k, y_bot), pt(x0 + y_top / k, y_top),
                        color=color, stroke_width=W_CURVE)

        def low_label(text, line, color):
            return formula(text, color=color, size=F_LABEL).next_to(line.get_start(), DOWN, buff=0.08)

        def arc_at(vertex, a, b, color, radius):
            return Angle(Line(vertex, vertex + unit_vec(a)), Line(vertex, vertex + unit_vec(b)),
                         radius=radius, color=color, stroke_width=3)

        def at_angle(text, vertex, deg, radius, color):
            return formula(text, color=color, size=F_LABEL).move_to(vertex + radius * unit_vec(deg))

        def crossing(deg2):
            k1 = np.tan(np.radians(PHI1))
            k2 = np.tan(np.radians(deg2))
            x = (k1 * A1 - k2 * A2) / (k1 - k2)
            return pt(x, k2 * (x - A2))

        # t=0.00
        ttl = title("Angle between two lines")
        self.play(Write(ttl), run_time=7.70)
        self.wait(0.72)
        self.play(Indicate(ttl, color=GOLD_T, scale_factor=1.08), run_time=0.90)

        # t=10.18
        self.wait(0.86)
        self.play(Create(ax), FadeIn(names), run_time=3.74)

        # t=14.54
        self.wait(0.62)
        l1 = make_line(A1, PHI1, OBJ1)
        l1_label = low_label("l_1", l1, OBJ1)
        self.play(Create(l1), Write(l1_label), run_time=2.08)

        # t=17.17
        self.wait(0.55)
        l2 = make_line(A2, PHI2_START, OBJ2)
        l2_label = low_label("l_2", l2, OBJ2)
        self.play(Create(l2), Write(l2_label), run_time=4.03)

        # t=21.20
        angle1 = arc_at(pt(A1), 0, PHI1, OBJ1, 0.45)
        phi1_label = at_angle(r"\varphi_1", pt(A1), 55, 0.75, OBJ1)
        self.play(Create(angle1), Write(phi1_label), run_time=3.88)

        # t=25.08
        angle2 = arc_at(pt(A2), 0, PHI2_START, OBJ2, 0.45)
        phi2_label = at_angle(r"\varphi_2", pt(A2), 25, 0.8, OBJ2)
        self.play(Create(angle2), Write(phi2_label), run_time=3.10)

        # t=28.42: formulas stacked in one column
        self.wait(0.24)
        m1_def = formula(r"m_1=\tan\varphi_1", color=OBJ1).move_to([COL, 2.4, 0])
        m2_def = formula(r"m_2=\tan\varphi_2", color=OBJ2).move_to([COL, 1.75, 0])
        self.play(Succession(Write(m1_def), Write(m2_def)), run_time=3.10)

        # t=31.88: the angle between the lines
        self.wait(0.36)
        P = crossing(PHI2_START)
        between = arc_at(P, PHI2_START, PHI1, BUILD, 0.42)
        q_label = at_angle("?", P, 90, 0.72, BUILD)
        self.play(Create(between), Write(q_label), run_time=7.58)

        # t=39.82
        self.wait(0.36)
        self.play(Indicate(between, color=BUILD, scale_factor=1.15),
                  Indicate(angle1, color=OBJ1, scale_factor=1.1),
                  Indicate(angle2, color=OBJ2, scale_factor=1.1), run_time=2.74)

        # t=42.56: phi = phi1 - phi2
        phi_fig = at_angle(r"\varphi", P, 90, 0.72, BUILD)
        phi_def = formula(r"\varphi=\varphi_1-\varphi_2", color=BUILD).move_to([COL, 1.1, 0])
        self.play(Transform(q_label, phi_fig), Write(phi_def), run_time=5.42)

        # t=48.64 -> 56.18: no on-screen note
        self.wait(0.66 + 7.54)

        # t=56.98
        self.wait(0.80)
        tan_f = formula(r"\tan\varphi", "=",
                        r"{\tan\varphi_1-\tan\varphi_2 \over 1+\tan\varphi_1\tan\varphi_2}")
        tan_f.move_to([COL, 0.05, 0])
        self.play(Write(tan_f), run_time=7.64)

        # t=65.34
        self.wait(0.72)
        tan_m = formula(r"\tan\varphi", "=", r"{m_1-m_2 \over 1+m_1 m_2}").move_to(tan_f)
        self.play(Transform(tan_f, tan_m), run_time=6.82)

        frac = tan_f[2]
        bar = max(frac.family_members_with_points(), key=lambda g: g.width)
        glyphs = [g for g in frac.family_members_with_points() if g is not bar]
        numerator = VGroup(*[g for g in glyphs if g.get_y() > bar.get_y()])
        denominator = VGroup(*[g for g in glyphs if g.get_y() < bar.get_y()])

        # t=75.00
        self.wait(2.84)
        formula_box = boxed(tan_f)
        self.play(Create(formula_box), run_time=5.80)

        # t=81.44
        self.wait(0.64)
        cases = body("Two special cases:", MUTED)
        parallel_cap = body("1) Parallel lines", OBJ1)
        perp_cap = body("2) Perpendicular lines", BUILD)
        cases.move_to([-3.6, 2.65, 0])
        parallel_cap.next_to(cases, RIGHT, buff=0.35)
        perp_cap.next_to(cases, RIGHT, buff=0.35)
        self.play(Write(cases), run_time=5.00)

        # t=87.00
        self.wait(0.56)
        self.play(Write(parallel_cap), run_time=2.84)

        # t=90.50: rotate l2 until parallel
        self.wait(0.66)
        l2_par = make_line(A2, PHI2_PARALLEL, OBJ2, y_top=2.9)
        self.play(
            Transform(l2, l2_par),
            Transform(l2_label, low_label("l_2", l2_par, OBJ2)),
            Transform(angle2, arc_at(pt(A2), 0, PHI2_PARALLEL, OBJ2, 0.45)),
            Transform(phi2_label, at_angle(r"\varphi_2", pt(A2), 55, 0.75, OBJ2)),
            FadeOut(between), FadeOut(q_label),
            run_time=9.10,
        )

        # t=99.60
        self.play(Indicate(formula_box, color=OBJ2, scale_factor=1.08), run_time=2.72)

        # t=102.96
        self.wait(0.64)
        note_pos = np.array([-2.4, -2.55, 0])
        m_eq = formula("m_1=m_2").move_to(note_pos)
        self.play(Indicate(numerator, color=BUILD, scale_factor=1.15), Write(m_eq), run_time=7.40)

        # t=111.00
        self.wait(0.64)
        par_res = formula(r"l_1\parallel l_2 \iff m_1=m_2").move_to([COL, -1.2, 0])
        self.play(Write(par_res), run_time=5.36)

        # t=117.18
        self.wait(0.82)
        l2_orig = make_line(A2, PHI2_START, OBJ2)
        self.play(
            Transform(l2, l2_orig),
            Transform(l2_label, low_label("l_2", l2_orig, OBJ2)),
            Transform(angle2, arc_at(pt(A2), 0, PHI2_START, OBJ2, 0.45)),
            Transform(phi2_label, at_angle(r"\varphi_2", pt(A2), 25, 0.8, OBJ2)),
            Transform(parallel_cap, perp_cap),
            FadeOut(m_eq),
            run_time=5.86,
        )

        # t=124.04
        self.wait(1.00)
        l2_perp = make_line(A2, PHI2_PERP, OBJ2, y_top=3.0)
        P_perp = crossing(PHI2_PERP)
        right_angle = arc_at(P_perp, PHI2_PERP, PHI1, BUILD, 0.35)
        ninety = at_angle(r"90^\circ", P_perp, 80, 0.7, BUILD)
        self.play(
            Transform(l2, l2_perp),
            Transform(l2_label, low_label("l_2", l2_perp, OBJ2)),
            Transform(angle2, arc_at(pt(A2), 0, PHI2_PERP, OBJ2, 0.45)),
            Transform(phi2_label, at_angle(r"\varphi_2", pt(A2), 17, 0.85, OBJ2)),
            Create(right_angle), Write(ninety),
            run_time=3.90,
        )

        def note(tex):
            return formula(tex, color=BUILD).move_to(note_pos)

        # t=128.72
        self.wait(0.78)
        algebra = note(r"\tan 90^\circ = \infty")
        self.play(Write(algebra), run_time=2.94)

        # t=132.18: the denominator vanishes
        self.wait(0.52)
        self.play(denominator.animate.set_color(BUILD), run_time=3.56)

        # t=137.08
        self.wait(1.34)
        self.play(Transform(algebra, note(r"\text{Denominator} \to 0")), run_time=2.60)

        # t=140.34
        self.wait(0.66)
        self.play(Transform(algebra, note("1+m_1 m_2=0")), run_time=4.12)

        # t=145.24
        self.wait(0.78)
        self.play(Transform(algebra, note("m_1 m_2 = -1")), run_time=5.08)

        # t=150.32
        perp_res = formula(r"l_1\perp l_2 \iff m_1 m_2=-1").move_to([COL, -2.2, 0])
        perp_box = boxed(perp_res)
        self.play(Write(perp_res), Create(perp_box), FadeOut(algebra),
                  denominator.animate.set_color(INK), run_time=11.30)

        # t=162.38
        self.wait(0.76)
        self.play(Indicate(perp_box, color=GOLD_T, scale_factor=1.1), run_time=3.64)
