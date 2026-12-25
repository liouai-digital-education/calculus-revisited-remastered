"""
Sequence 13 -- "Set theory + circle" (definition / worked example).
Source: lecture1_audio.mp3, interval [817.01s, 935.07s] (target duration
118.06s; actual cut duration 118.10s, see manim/lecture1_seg13_audio.mp3).
Timestamps: faster-whisper word-level timestamps,
lecture1_whisper_timestamps.json (same file as sequences 1-12).

Start bound (817.01s) = start of "Let's look at the following set that also
should review our language of sets for us." -- opens Board 3, top left
(new board vs. sequence 12, which was oral-only). This is the exact end of
sequence 12 (see lecture1_seg12.py, which ends at 816.55s).

End bound (935.07s) = end of "...whether we're thinking of this thing
algebraically or geometrically." This closes the algebraic/geometric
equivalence of S with the circle. The very next words (935.61s, "On the
other hand, watch what our picture seems to give us that we didn't have
before.") pivot to the topic of sequence 14 (inequalities <-> inside/outside
the circle, Sec 44-48) -- same board, but a clear content/topic shift
(membership testing -> region/inequality reasoning), matching
lecture1_analysis_english.md item 13 vs. item 14.

Board reference (lecture1_photos.pdf, page 2 / "board_1", top-left panel,
i.e. Board 3): exactly reproduced here --
    S = {(x,y): x^2+y^2=25}
    (3,4) e S ,  (1,2) !e S
    [circle, radius r, right triangle with legs x, y, point (x,y) marked
     near the top of the circle]
    x^2+y^2=25   (restated under the circle)
    (1,2) !e S
    "inside" the circle   <- NOT animated here: this annotation belongs to
    sequence 14's topic (inside/outside via inequalities) and is left for
    that scene, per the segmentation boundary above.

Timing correspondence table (t_local = t_absolute - 817.01):

start_abs | end_abs | local_start | local_end | spoken cue (verbatim whisper) | visual action
817.01 | 820.11 | 0.00   | 3.10   | "Let's look at the following set that also should review our" | Write title "Sets" (heading)
820.11 | 821.19 | 3.10   | 4.18   | "language of sets for us."                                      | hold (title settles)
821.81 | 825.89 | 4.80   | 8.88   | "Let s be the set of all ordered pairs, x comma y, such that"   | Write "S = {(x,y) :" (opening set-builder notation)
825.89 | 828.11 | 8.88   | 11.10  | "x squared plus y squared equals 25."                            | Write "x^2 + y^2 = 25 }" (complete the set-builder expression)
828.91 | 834.49 | 11.90  | 17.48  | "Question, does the ordered pair 3 comma 4 belong to s?"         | Write "(3,4) ? S" (query with question mark placeholder)
834.95 | 835.89 | 18.94  | 19.88  | "Answer, yes."                                                    | Transform "?" -> a large checkmark next to (3,4)
836.45 | 837.09 | 19.94  | 20.58  | "How do we know?"                                                | hold
837.51 | 839.05 | 20.50  | 22.04  | "Well, we have a test for membership."                           | Write caption "membership test:" (small, under set def)
839.05 | 840.55 | 22.04  | 23.54  | "We're supposed to do what?"                                     | hold
840.95 | 845.79 | 23.94  | 28.78  | "Square each of the entries, each of the numbers, add them, and" | Write generic recipe "x^2 + y^2" (symbolic, no numbers yet)
845.79 | 849.31 | 28.78  | 32.30  | "if the answer is 25, then that ordered pair belongs to s."      | append "= 25 ?" to the recipe
849.77 | 854.01 | 32.76  | 37.00  | "3 squared plus 4 squared is 25, so this pair belongs to s."     | Write "3^2 + 4^2 = 25" (substituted), then finalize checkmark, write "(3,4) in S"
854.49 | 855.83 | 33.48(*)/37.48 | 38.82  | "How about 1 comma 2?"                                    | Write "(1,2) ? S" (second query)
856.31 | 860.77 | 39.30  | 43.76  | "Well, 1 squared plus 2 squared is 1 plus 4, which is 5."        | Write "1^2 + 2^2 = 1 + 4 = 5" (substituted computation)
861.23 | 865.97 | 44.22  | 48.96  | "5 is not equal to 25, so 1 comma 2 does not belong to s."       | Write "5 != 25", Transform "?" -> cross mark, write "(1,2) not in S"
866.79 | 871.13 | 49.78  | 54.12  | "Well, did we need any geometry to be able to visualize this result?" | Indicate the two membership results (no geometry needed yet)
871.71 | 876.77 | 54.70  | 59.76  | "Hopefully, one did not need any geometry to visualize this result." | hold / small caption "(purely algebraic so far)"
877.27 | 885.57 | 60.26  | 68.56  | "On the other hand, then, what does it mean in analytic geometry when we say that x squared plus y squared equals 25 is a circle?" | FadeOut algebra-only captions (keep S def + membership results); Write question "...= 25 is a circle?"
886.35 | 893.55 | 69.34  | 76.54  | "As badly as I draw, x squared plus y squared equals 25 looks less like a circle than the circle I drew over here." | Draw a rough freehand-looking circle placeholder, then Transform into the clean circle (self-deprecating drawing beat)
894.17 | 896.19 | 77.16  | 79.18  | "You see, what we really mean is this."                          | hold, point to circle
896.83 | 903.51 | 79.82  | 86.50  | "Consider all the points in the plane, x comma y, for which x squared plus y squared equals 25." | Draw coordinate axes; Create circle of radius 5 (scaled)
904.27 | 911.29 | 87.26  | 94.28  | "These are precisely the points on this particular circle, and the easiest way to see that, of course, is that since the" | Indicate circle
911.29 | 918.81 | 94.28  | 101.80 | "radius of the circle is 5, and the point x comma y means that this length is x and this length is y, notice that" | Draw radius segment labeled r=5; draw right triangle with legs labeled x and y up to point (x,y) on the circle
918.81 | 925.13 | 101.80 | 108.12 | "from the Pythagorean theorem, we see it once that x squared plus y squared equals 25." | Write Pythagorean identity "x^2 + y^2 = 5^2 = 25" next to the triangle
926.91 | 935.07 | 109.90 | 118.06 | "Now, again, the solution set to this equation is our set S, whether we're thinking of this thing algebraically or geometrically." | Write closing statement "S = {(x,y): x^2+y^2=25} = circle of radius 5" (algebra <-> geometry equivalence), FadeOut

(*) Note: there is a small silent gap 849.31->849.77 and the two entries at
854.01/854.49 are contiguous; local times below are computed directly from
absolute timestamps (local = absolute - 817.01) and every wait/run_time in
the code is derived from consecutive cue boundaries in this table, not
guessed.
"""

from manim import *
import numpy as np
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "assets"))
from charte import *


class Lecture1Seg13(Scene):
    def at(self, t):
        """Wait until local time t (seconds from the segment start)."""
        if t - self.renderer.time > 1 / 60:
            self.wait(t - self.renderer.time)

    def construct(self):
        # Cue times are those of the table above.
        heading = title("Sets")
        self.play(Write(heading), run_time=3.10)

        self.at(4.80)
        set_open = formula("S", "=", r"\{(x,y):", size=F_MAIN)
        set_close = formula("x^2+y^2=25", r"\}", size=F_MAIN)
        set_close.next_to(set_open, RIGHT, buff=0.15)
        set_def = VGroup(set_open, set_close).move_to(UP * 2.25)
        set_close.align_to(set_open, DOWN)
        self.play(Write(set_open), run_time=4.08)
        self.play(Write(set_close), run_time=2.22)

        # two columns, below the membership-test line
        cx1, cx2 = -3.2, 3.2
        y_query, y_calc, y_concl = 0.15, -0.8, -1.75

        self.at(11.90)
        query1 = formula(r"(3,4)\in S", r"\;?").move_to([cx1, y_query, 0])
        self.play(Write(query1), run_time=5.58)

        self.at(18.94)
        check1 = formula(r"\checkmark", color=OBJ2, size=F_MAIN)
        check1.next_to(query1[0], RIGHT, buff=0.3)
        self.play(Transform(query1[1], check1), run_time=0.94)

        self.at(20.55)
        caption = body("Membership test:", color=MUTED)
        test = formula("x^2+y^2", "=25", r"\;?")
        VGroup(caption, test).arrange(RIGHT, buff=0.4).move_to(UP * 1.2)
        self.play(Write(caption), run_time=1.54)

        self.at(23.94)
        self.play(Write(test[0]), run_time=4.84)
        self.play(Write(VGroup(test[1], test[2])), run_time=3.52)

        self.at(32.76)
        sub1 = formula("3^2+4^2=25").move_to([cx1, y_calc, 0])
        self.play(Write(sub1), run_time=2.2)
        belongs1 = formula(r"(3,4)\in S", color=OBJ2).move_to([cx1, y_concl, 0])
        self.play(Write(belongs1), run_time=2.04)

        self.at(37.48)
        query2 = formula(r"(1,2)\in S", r"\;?").move_to([cx2, y_query, 0])
        self.play(Write(query2), run_time=1.34)

        self.at(39.30)
        sub2 = formula("1^2+2^2", "=1+4", "=5").move_to([cx2, y_calc, 0])
        self.play(Write(sub2), run_time=4.46)

        self.at(44.22)
        neq = formula(r"5\neq 25", r"\quad\text{so}\quad", r"(1,2)\notin S")
        neq.move_to([cx2, y_concl, 0])
        neq[2].set_color(WRONG)
        self.play(Write(neq[0]), run_time=1.6)
        cross2 = formula(r"\times", color=WRONG, size=F_TITLE)
        cross2.next_to(query2[0], RIGHT, buff=0.3)
        self.play(Transform(query2[1], cross2), run_time=1.0)
        self.play(Write(VGroup(neq[1], neq[2])), run_time=2.14)

        block = VGroup(caption, test, query1, sub1, belongs1, query2, sub2, neq)

        self.at(49.78)
        self.play(Indicate(VGroup(belongs1, neq[2]), color=BUILD, scale_factor=1.1), run_time=4.34)

        self.at(54.70)
        no_geo = body("(Purely algebraic so far)", color=MUTED, size=F_LABEL).move_to(DOWN * 2.6)
        self.play(Write(no_geo), run_time=5.06)

        self.at(60.26)
        self.play(FadeOut(no_geo), FadeOut(block), run_time=0.8)
        question = body(r"$x^2+y^2=25$: a circle?", size=F_SECTION)
        self.play(Write(question), run_time=4.0)

        # t=79.82: "Consider all the points in the plane..." -> circle at 1:20, then axes
        self.at(79.50)
        self.play(FadeOut(question), run_time=0.5)
        ax = axes([-6, 6, 1], [-6, 6, 1], 4.4, 4.4).move_to([-3.0, -0.7, 0])
        center = ax.c2p(0, 0)
        radius = ax.c2p(5, 0)[0] - center[0]
        circle = Circle(radius=radius, color=INK, stroke_width=W_CURVE).move_to(center)
        self.play(Create(circle), run_time=2.0)
        names = VGroup(*axis_names(ax))
        self.play(Create(ax), FadeIn(names), run_time=3.5)

        self.at(87.26)
        self.play(Indicate(circle, color=BUILD, scale_factor=1.05), run_time=7.02)

        self.at(94.28)
        a = 40 * DEGREES
        x, y = 5 * np.cos(a), 5 * np.sin(a)
        p, foot = ax.c2p(x, y), ax.c2p(x, 0)
        radius_line = Line(center, p, color=BUILD, stroke_width=W_CURVE)
        radius_label = formula("r=5", color=BUILD, size=F_LABEL)
        radius_label.move_to((center + p) / 2 + 0.3 * np.array([-np.sin(a), np.cos(a), 0]))
        leg_x = Line(center, foot, color=OBJ1, stroke_width=W_CURVE)
        leg_y = Line(foot, p, color=OBJ2, stroke_width=W_CURVE)
        label_x = formula("x", color=OBJ1, size=F_LABEL).next_to(leg_x, DOWN, buff=0.14)
        label_y = formula("y", color=OBJ2, size=F_LABEL).next_to(leg_y, RIGHT, buff=0.08)
        dot = point(p, color=INK)
        dot_label = formula("(x,y)", size=F_LABEL).next_to(dot, UR, buff=0.08)
        self.play(Create(radius_line), Write(radius_label), run_time=3.0)
        self.play(Create(leg_x), Create(leg_y), Write(label_x), Write(label_y),
                  FadeIn(dot), Write(dot_label), run_time=4.52)

        pyth = formula("x^2+y^2", "=5^2", "=25", size=F_MAIN).move_to([3.0, 0.4, 0])
        self.play(Write(pyth), run_time=6.32)

        # conclusion to the right of the circle
        self.at(109.90)
        closing = formula(r"S=\{(x,y):x^2+y^2=25\}", r"=\text{circle of radius }5")
        closing.arrange(DOWN, buff=0.25).move_to([3.0, -1.4, 0])
        frame = boxed(closing)
        self.play(Write(closing), run_time=5.5)
        self.play(Create(frame), run_time=1.0)

        self.at(116.9)
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=1.0)
