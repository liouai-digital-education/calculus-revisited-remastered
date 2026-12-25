"""
Sequence 12 -- "Linguistic aside" (meta-observation).
Source: lecture1_audio.mp3, interval [763.19s, 816.55s] (target duration
53.36s; actual cut duration 53.36s, see manim/lecture1_seg12_audio.mp3).
Timestamps: faster-whisper word-level timestamps,
lecture1_whisper_timestamps.json (same file as sequences 1-11).

Start bound (763.19s) = start of the word "And" opening "And by the way, as
a rather interesting aside, notice the geometric influence on how we read
this." -- exact end bound of sequence 11 (see lecture1_seg11.py).

End bound (816.55s) = end of "Let me give you another example of this."
-- the transitional sentence that closes the aside and hands off to sequence
13 (Sec 40-43, set theory + circle, which opens a NEW board, Board 3, top
left, starting at "Let's look at the following set...", 817.01s).

This segment is confirmed ORAL ONLY (lecture1_analysis_english.md, item 12,
Sec 36: "oral only"). No board reference exists for it in lecture1_photos.pdf.
Accordingly, NO board content is fabricated here. The visuals built for this
scene are explicitly ORIGINAL, ILLUSTRATIVE material (clearly commented as
such below) built only to make the professor's own spoken point legible on
screen: that everyday algebraic vocabulary ("squared", "cubed") is inherited
from geometric shapes (square, cube), whereas the fourth power has no such
geometric name and is spoken plainly as "to the fourth power". This mirrors
the counter-example already established in sequence 11 -- no new mathematical
claim is introduced, only a vocabulary observation.

Timing correspondence table (t_local = t_absolute - 763.19):

start_abs | end_abs | local_start | local_end | spoken cue (verbatim whisper) | visual action
763.19 | 766.33 | 0.00  | 3.14  | "And by the way, as a rather interesting aside, notice the" | Write title "A linguistic aside"
766.33 | 768.81 | 3.14  | 5.62  | "geometric influence on how we read this."                  | Write subtitle "geometric influence on how we read algebra"
769.13 | 771.91 | 5.94  | 8.72  | "This is called a plus b to the fourth power."               | Write MathTex "(a+b)^4" label "to the fourth power" (plain, no geometric name), small crossed placeholder icon reused conceptually (grey box, "?")
772.31 | 775.35 | 9.12  | 12.16 | "But somehow or other, we don't call this one a plus b to"   | FadeOut plain-fourth grouping shifts aside; Write MathTex "(a+b)^3"
775.35 | 780.41 | 12.16 | 17.22 | "the third power, we call it a plus b cubed, suggesting"     | Write word "cubed" next to a wireframe cube icon (ORIGINAL illustrative icon)
780.41 | 782.63 | 17.22 | 19.44 | "the geometric configuration of the cube."                   | Indicate/Highlight cube icon
782.63 | 786.43 | 19.44 | 23.24 | "And here we don't usually say a plus b to the second power," | Write MathTex "(a+b)^2"
786.75 | 788.83 | 23.56 | 25.64 | "we say a plus b squared."                                    | Write word "squared" next to a square icon (ORIGINAL illustrative icon)
790.05 | 794.17 | 26.86 | 30.98 | "You see, the idea is that when the picture is available, it" | Indicate the (a+b)^2 / (a+b)^3 group (picture available)
794.17 | 800.09 | 30.98 | 36.90 | "gives us a tremendous insight ... visualize what's"          | Move/emphasize group toward "insight" label
800.09 | 800.99 | 36.90 | 37.80 | "happening analytically."                                     | small pulse on group
801.45 | 804.79 | 38.26 | 41.60 | "In fact, what usually happens is we use the picture to"      | Indicate the (a+b)^4 group (picture NOT available)
804.79 | 807.69 | 41.60 | 44.50 | "justify what's happening analytically when we can see"       | keep (a+b)^4 group highlighted (no icon, plain name)
807.69 | 810.47 | 44.50 | 47.28 | "the picture and then just carry the analytic part"           | hold
810.47 | 813.67 | 47.28 | 50.48 | "through unimpeded in the case where we"                       | hold
813.67 | 814.47 | 50.48 | 51.28 | "can't draw the picture."                                      | hold, cross icon fades in faintly over (a+b)^4 slot (reprise of seg11 "no picture" cross)
815.07 | 816.55 | 51.88 | 53.36 | "Let me give you another example of this."                    | FadeOut all (transition to sequence 13)

REVISION (user request): the three formulas share one horizontal line, the
three words are aligned on one line just below, icons under them; arrows are
LaTeX arrows.

All run_time / wait values below are computed directly from this table
(local_end[i] - local_start[i] for the animation spanning cue i; wait fills
any residual gap before the next cue). No pacing was guessed.
"""

from manim import *
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "assets"))
from charte import *


class Lecture1Seg12(Scene):
    def construct(self):
        # ---- t=0.00 - 3.14: "And by the way ... notice the" ----
        head = title("A linguistic aside")
        self.play(Write(head), run_time=3.14)

        # ---- t=3.14 - 5.62: "geometric influence on how we read this." ----
        subtitle = body("Geometric influence on how we read algebra", color=MUTED,
                        size=F_SECTION)
        subtitle.next_to(head, DOWN, buff=0.35)
        self.play(Write(subtitle), run_time=2.48)
        self.wait(0.32)  # 5.62 -> 5.94

        # Layout: three columns; one line of formulas, one line of words,
        # one line of icons.
        X2, X3, X4 = -4.0, 0.0, 4.0
        Y_EXPR, Y_NAME, Y_ICON = 0.9, 0.1, -1.25

        def expression(n, x, color):
            return formula(f"(a+b)^{n}", color=color, size=F_MAIN).move_to([x, Y_EXPR, 0])

        def word(text, x, color):
            # "Mg" strut: common baseline for the three words.
            t = Tex(r"\vphantom{Mg}" + text, font_size=F_BODY, color=color)
            return t.move_to([x, Y_NAME, 0])

        # ---- t=5.94 - 8.72: "This is called a plus b to the fourth power." ----
        # No geometric name: grey question-mark placeholder (illustrative).
        expr4 = expression(4, X4, INK)
        name4 = word("``to the fourth power''", X4, MUTED)
        icon4 = Square(side_length=1.0, color=MUTED, fill_opacity=0.25).move_to([X4, Y_ICON, 0])
        qmark = body("?", color=INK, size=F_SECTION).move_to(icon4)
        icon4_group = VGroup(icon4, qmark)

        self.play(Write(expr4), run_time=1.4)
        self.play(Write(name4), run_time=1.0)
        self.play(FadeIn(icon4_group, scale=0.8), run_time=0.38)
        # cue ends exactly at 8.72 by construction (no residual wait needed)

        # ---- t=9.12 - 12.16: "But somehow ... we don't call ... a plus b to" ----
        self.wait(0.4)  # 8.72 -> 9.12 (silence gap in cue boundary)
        expr3 = expression(3, X3, OBJ2)
        self.play(Write(expr3), run_time=3.04)

        # ---- t=12.16 - 17.22: "the third power, we call it a plus b cubed, suggesting" ----
        front = Square(side_length=0.85, color=OBJ2, stroke_width=W_CURVE,
                       fill_color=OBJ2, fill_opacity=0.25)
        back = Square(side_length=0.85, color=OBJ2, stroke_width=W_BUILD).shift(0.35 * UR)
        cube = VGroup(back, *[
            Line(front.get_corner(c), back.get_corner(c), color=OBJ2, stroke_width=W_BUILD)
            for c in (UL, UR, DR, DL)
        ], front).move_to([X3, Y_ICON, 0])
        name3 = word("cubed", X3, OBJ2)
        self.play(Write(name3), run_time=2.5)
        self.play(Create(cube), run_time=2.56)

        # ---- t=17.22 - 19.44: "the geometric configuration of the cube." ----
        self.play(Indicate(cube, color=BUILD, scale_factor=1.15), run_time=2.22)

        # ---- t=19.44 - 23.24: "And here we don't usually say a plus b to the second power," ----
        expr2 = expression(2, X2, OBJ1)
        self.play(Write(expr2), run_time=3.8)

        # ---- t=23.56 - 25.64: "we say a plus b squared." ----
        self.wait(0.32)  # 23.24 -> 23.56
        square = Square(side_length=1.0, color=OBJ1, stroke_width=W_CURVE,
                        fill_color=OBJ1, fill_opacity=0.25).move_to([X2, Y_ICON, 0])
        name2 = word("squared", X2, OBJ1)
        self.play(Write(name2), Create(square), run_time=2.08)

        full_group2 = VGroup(expr2, name2, square)
        full_group3 = VGroup(expr3, name3, cube)
        full_group4 = VGroup(expr4, name4, icon4_group)
        picture_group = VGroup(full_group2, full_group3)

        # ---- t=26.86 - 30.98: "You see, the idea is that when the picture is
        # available, it gives us a tremendous insight ..." ----
        self.wait(1.22)  # 25.64 -> 26.86
        self.play(Indicate(picture_group, color=BUILD, scale_factor=1.08), run_time=4.12)

        # ---- t=30.98 - 37.80: "gives us a tremendous insight ... visualize what's
        # happening analytically." ----
        insight_label = body(r"Picture $\to$ insight", color=BUILD)
        insight_label.move_to([(X2 + X3) / 2, -2.5, 0])
        self.play(Write(insight_label), run_time=5.92)
        self.wait(0.9)  # 36.90 -> 37.80

        # ---- t=38.26 - 44.50: "In fact ... we use the picture to justify what's
        # happening analytically when we can see the picture" ----
        self.wait(0.46)  # 37.80 -> 38.26
        self.play(Indicate(full_group4, color=BUILD, scale_factor=1.08), run_time=6.24)

        # ---- t=44.50 - 51.28: hold, "and then just carry the analytic part through
        # unimpeded ... can't draw the picture." ----
        no_picture_label = body(r"No picture $\to$ algebra still works", color=MUTED)
        no_picture_label.move_to([X4 - 0.2, -2.5, 0])
        self.play(Write(no_picture_label), run_time=2.78)
        cross = Cross(icon4_group, stroke_color=WRONG, stroke_width=5)
        self.play(Create(cross), run_time=3.2)
        self.wait(0.8)  # 50.48 -> 51.28

        # ---- t=51.88 - 53.36: "Let me give you another example of this." ----
        self.wait(0.6)  # 51.28 -> 51.88
        everything = VGroup(
            head, subtitle, full_group2, full_group3, full_group4,
            insight_label, no_picture_label, cross,
        )
        self.play(FadeOut(everything), run_time=1.48)
