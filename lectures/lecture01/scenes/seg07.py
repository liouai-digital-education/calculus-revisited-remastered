"""
Sequence 7 -- "Generalization: input = ordered pair" (generalization).
Source: lecture1_audio.mp3, interval [437.76s, 511.32s] (target duration
73.56s; actual cut duration 73.56s, see manim/seg07_audio_cut.mp3).
Timestamps: faster-whisper (word_timestamps=True),
lecture1_whisper_timestamps.json (same file as sequences 1-6).

Start bound (437.76s) = start of the word "By" opening "By the way, there's
no reason why the input has to be a single number", which is exactly the end
bound of sequence 6 (see lecture1_seg06.py).

End bound (511.32s) = start of the word "But" opening "But again, observe
that I at no time needed a picture to visualize what was happening here.",
which is the opening remark of sequence 8 (the aside on the dimensional
limit of visualization, Sec 27-28 of lecture1_analysis_english.md, purely
oral, no new board). Everything strictly before that word belongs to
sequence 7 (Sec 25-27: the volume machine V = pi r^2 h, taking the ordered
pair (r,h) as input, and the two numeric computations (2,3) -> 12 pi and
(3,2) -> 18 pi, which echo step 4's point that order matters).

Board content reused (Board 2 / bottom photo of lecture1_photos.pdf page 1,
verified directly on the photo rendered via `pdftoppm -png -r 150`): the
board shows EXACTLY, below the s=16t^2 / distance-machine diagram already
used in sequence 6:
    V = pi r^2 h
    (r,h) --> [V-machine] --> pi r^2 h
    (2,3) --> 12 pi
    (3,2) --> 18 pi
This is reproduced faithfully below (same machine-diagram visual language as
sequence 6: box + labelled input/output arrows) with no extra invented
diagram elements.

Timing correspondence table (t_local = t_absolute - 437.76):

start_abs | end_abs | local_start | local_end | spoken cue (verbatim whisper)                                          | visual action
437.76    | 442.32  | 0.00        | 4.56      | "By the way, there's no reason why the input has to be a single number." | Write Title("Input = Ordered Pair")
442.62    | 446.44  | 4.86        | 8.68      | "For example, why couldn't the input be an ordered pair of numbers?"      | Write Text("(r, h) ?") teaser near title
447.34    | 449.72  | 9.58        | 11.96     | "Among other things, let's take a simple geometric example."             | silence / brief pause (fade teaser)
450.18    | 457.86  | 12.42       | 20.10     | "Consider, for example, finding the volume of a cylinder in terms of the radius of its base and the height." | FadeOut teaser, Create cylinder sketch (circle base + height segment, labels r, h)
458.52    | 463.50  | 20.76       | 25.74     | "We know from solid geometry that the volume is pi r squared h."         | Write MathTex("V = \\pi r^2 h")
464.14    | 469.54  | 26.38       | 31.78     | "We can therefore think of a volume machine where the input is the ordered pair r"| Create Rectangle + Write Text("V-machine") inside it + Create arrow_in
469.54    | 475.82  | 31.78       | 38.06     | ",h, and the output is the single number pi r squared h."                | Write Text("(r,h)") on arrow_in + Create arrow_out + Write MathTex("\\pi r^2 h") on arrow_out
476.26    | 478.94  | 38.50       | 41.18     | "By the way, notice here the meaning of ordered pair."                   | Indicate(machine group, scale_factor=1.05)
479.66    | 483.12  | 41.90       | 45.36     | "You see, if the pair 2,3 goes into the machine, notice"                 | Write MathTex("(2,3) \\to") to the left of the machine, FadeOut cylinder sketch to make room
483.60    | 487.62  | 45.84       | 49.86     | "that the recipe here says what? You square the first member of the pair."| Indicate(arrow_in / machine, scale_factor=1.05) -- recall the recipe
488.08    | 497.40  | 50.32       | 59.64     | "In other words, if 2,3 is the input, we square 2, which is 4, multiply by 3, which is 12, and 12 times pi, of course, is 12 pi." | Write MathTex("12\\pi") to complete "(2,3) \\to 12\\pi"
497.90    | 500.88  | 60.14       | 63.12     | "On the other hand, if the input is 3,2, the first"                      | Write MathTex("(3,2) \\to") below the first line
501.32    | 510.42  | 63.56       | 72.66     | "member is 3, our recipe squares the first member, that would be 9, times 2 is 18, times pi is 18 pi." | Write MathTex("18\\pi") to complete "(3,2) \\to 18\\pi"
510.42    | 511.32  | 72.66       | 73.56     | (silence before "But again, observe..." opens sequence 8, not treated here) | wait -> end of scene

No content beyond these words is added: the dimensional-limit-of-
visualization aside (Sec 27-28, sequence 8) is not treated here.
"""

from manim import *
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "assets"))
from charte import *


class Lecture1Seg07(Scene):
    def construct(self):
        # 0.00 -> 4.56s (=437.76 -> 442.32):
        # "By the way, there's no reason why the input has to be a single
        # number."
        head = title("Input = ordered pair")
        self.play(Write(head), run_time=4.56)

        # 4.86 -> 8.68s (=442.62 -> 446.44):
        # "For example, why couldn't the input be an ordered pair of
        # numbers?"
        self.wait(4.86 - 4.56)
        teaser = MathTex("(r,\\,h)\\ ?", font_size=F_MAIN)
        teaser.next_to(head, DOWN, buff=0.5)
        self.play(Write(teaser), run_time=8.68 - 4.86)

        # 9.58 -> 11.96s (=447.34 -> 449.72):
        # "Among other things, let's take a simple geometric example."
        self.wait(9.58 - 8.68)
        self.wait(11.96 - 9.58)

        # 12.42 -> 20.10s (=450.18 -> 457.86):
        # "Consider, for example, finding the volume of a cylinder in terms
        # of the radius of its base and the height."
        self.wait(12.42 - 11.96)
        self.play(FadeOut(teaser), run_time=0.3)

        # Simple cylinder sketch: ellipse base + vertical height segment,
        # labelled r (radius of base) and h (height).
        base = Ellipse(width=2.4, height=0.7, color=OBJ2)
        base.move_to(LEFT * 3.2 + UP * 0.4)
        top = base.copy().shift(UP * 1.8)
        side_left = Line(base.get_left(), top.get_left(), color=OBJ2)
        side_right = Line(base.get_right(), top.get_right(), color=OBJ2)
        cylinder = VGroup(top, side_left, side_right, base)
        r_line = Line(base.get_center(), base.get_right(), color=BUILD)
        r_label = formula("r", color=BUILD, size=F_LABEL).next_to(
            r_line, UP, buff=0.08
        )
        h_line = Line(base.get_center(), top.get_center(), color=BUILD)
        h_label = formula("h", color=BUILD, size=F_LABEL).next_to(
            h_line, LEFT, buff=0.1
        )
        cylinder_group = VGroup(cylinder, r_line, r_label, h_line, h_label)
        self.play(
            Create(cylinder),
            Create(r_line), Write(r_label),
            Create(h_line), Write(h_label),
            run_time=20.10 - 12.42 - 0.3,
        )

        # 20.76 -> 25.74s (=458.52 -> 463.50):
        # "We know from solid geometry that the volume is pi r squared h."
        self.wait(20.76 - 20.10)
        volume_eq = MathTex("V", "=", "\\pi r^2 h", font_size=F_MAIN)
        volume_eq.next_to(head, DOWN, buff=0.5)
        volume_box = boxed(volume_eq)
        self.play(Write(volume_eq), run_time=25.74 - 20.76 - 0.6)
        self.play(Create(volume_box), run_time=0.6)

        # 26.38 -> 31.78s (=464.14 -> 469.54):
        # "We can therefore think of a volume machine where the input is the
        # ordered pair r"
        self.wait(26.38 - 25.74)
        machine_box = Rectangle(width=3.0, height=1.1, color=WHITE)
        machine_box.move_to(RIGHT * 0.5 + DOWN * 0.7)
        machine_label = body("$V$-machine")
        machine_label.move_to(machine_box.get_center())
        arrow_in = Arrow(
            machine_box.get_left() + LEFT * 2.0,
            machine_box.get_left(),
            buff=0, stroke_width=3, tip_length=TIP,
        )
        self.play(
            Create(machine_box),
            Write(machine_label),
            Create(arrow_in),
            run_time=31.78 - 26.38,
        )

        # 31.78 -> 38.06s (=469.54 -> 475.82):
        # ",h, and the output is the single number pi r squared h."
        rh_label = formula("(r,h)")
        rh_label.next_to(arrow_in, UP, buff=0.15)
        arrow_out = Arrow(
            machine_box.get_right(),
            machine_box.get_right() + RIGHT * 2.0,
            buff=0, stroke_width=3, tip_length=TIP,
        )
        out_formula = formula("\\pi r^2 h")
        out_formula.next_to(arrow_out, UP, buff=0.15)
        self.play(
            Write(rh_label),
            Create(arrow_out),
            Write(out_formula),
            run_time=38.06 - 31.78,
        )

        machine_group = VGroup(
            machine_box, machine_label, arrow_in, rh_label,
            arrow_out, out_formula,
        )

        # 38.50 -> 41.18s (=476.26 -> 478.94):
        # "By the way, notice here the meaning of ordered pair."
        self.wait(38.50 - 38.06)
        self.play(
            Indicate(machine_group, scale_factor=1.05, color=BUILD),
            run_time=41.18 - 38.50,
        )

        # 41.90 -> 45.36s (=479.66 -> 483.12):
        # "You see, if the pair 2,3 goes into the machine, notice"
        self.wait(41.90 - 41.18)
        self.play(FadeOut(cylinder_group), run_time=0.4)
        computations = VGroup()
        line1_in = MathTex("(2,3)\\ \\to", font_size=F_BODY)
        line1_in.next_to(machine_group, DOWN, buff=0.45).align_to(
            volume_eq, LEFT
        )
        self.play(Write(line1_in), run_time=45.36 - 41.90 - 0.4)

        # 45.84 -> 49.86s (=483.60 -> 487.62):
        # "that the recipe here says what? You square the first member of
        # the pair."
        self.wait(45.84 - 45.36)
        self.play(
            Indicate(VGroup(machine_box, machine_label, arrow_in), scale_factor=1.05, color=BUILD),
            run_time=49.86 - 45.84,
        )

        # 50.32 -> 59.64s (=488.08 -> 497.40):
        # "In other words, if 2,3 is the input, we square 2, which is 4,
        # multiply by 3, which is 12, and 12 times pi, of course, is 12 pi."
        self.wait(50.32 - 49.86)
        line1_out = MathTex("12\\pi", font_size=F_BODY)
        line1_out.next_to(line1_in, RIGHT, buff=0.2)
        self.play(Write(line1_out), run_time=59.64 - 50.32)

        # 60.14 -> 63.12s (=497.90 -> 500.88):
        # "On the other hand, if the input is 3,2, the first"
        self.wait(60.14 - 59.64)
        line2_in = MathTex("(3,2)\\ \\to", font_size=F_BODY)
        line2_in.next_to(line1_in, DOWN, buff=0.3).align_to(line1_in, LEFT)
        self.play(Write(line2_in), run_time=63.12 - 60.14)

        # 63.56 -> 72.66s (=501.32 -> 510.42):
        # "member is 3, our recipe squares the first member, that would be
        # 9, times 2 is 18, times pi is 18 pi."
        self.wait(63.56 - 63.12)
        line2_out = MathTex("18\\pi", font_size=F_BODY)
        line2_out.next_to(line2_in, RIGHT, buff=0.2)
        self.play(Write(line2_out), run_time=72.66 - 63.56)

        # 72.66 -> 73.56s (=510.42 -> 511.32): silence before "But again,
        # observe..." opens sequence 8 (not treated here).
        self.wait(73.56 - 72.66)
