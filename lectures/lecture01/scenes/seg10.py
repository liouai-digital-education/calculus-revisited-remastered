"""
Sequence 10 -- "Extension to the cube" (generalization with geometric proof).
Source: lecture1_audio.mp3, interval [647.11s, 698.49s] (target duration
51.38s; actual cut duration 51.38s, see manim/seg10_audio_cut.mp3).
Timestamps: faster-whisper word-level timestamps,
lecture1_whisper_timestamps.json (same file as sequences 1-9).

Start bound (647.11s) = start of the word "By" opening "By the way, we could
continue this with a cube over here.", the exact end bound of sequence 9
(see lecture1_seg09.py).

End bound (698.49s) = start of the word "Now" opening "Now, the key step is
this.", the transitional sentence that opens sequence 11 (Sec 34-35, the
(a+b)^4 counter-example via the binomial theorem). Everything strictly
before that word belongs to sequence 10 (Sec 33): the algebraic identity
(a+b)^3 = a^3+3a^2b+3ab^2+b^3 and the professor's oral description of how it
could be justified by subdividing a cube of side (a+b) into 8 sub-volumes.

Board content reused (lecture1_photos.pdf, Board 2, verified by direct
inspection of the rasterized photo, manim/board_photo-1.png):
  (a+b)^3   [circled "3", same style as the circled "2" on the (a+b)^2 line]
  a^3 + 3a^2b + 3ab^2 + b^3
IMPORTANT -- unlike the (a+b)^2 panel just above it (which has an actual
drawn 2x2 grid with cells a^2, ab, ab, b^2), Board 2 does NOT contain any
drawn cube or subdivided-cube diagram for the cube identity: only the two
lines of text/formula above are visible on the board. This was verified
directly against the photo, not assumed from the analysis document (whose
own reference for this step, Sec 33, is thin and does not by itself confirm
the presence or absence of a diagram).

Consequently, the equation "(a+b)^3 = a^3+3a^2b+3ab^2+b^3" below is
reproduced verbatim from the board, but the entire cube/subdivision drawing
that follows is an ORIGINAL ILLUSTRATIVE SKETCH built to accompany the
professor's purely oral description ("we could now draw a cube whose side
is a plus b... divided into eight pieces, one of size a by a by a, three of
size a by a by b, three of size a by b by b, and one of size b by b by b").
This is the same treatment sequence 8 gave to an oral-only argument: a
schematic (here, a simple isometric wireframe cube subdivided into a 2x2x2
grid), not a reconstruction of any board content. No formula, count, or
label is invented beyond what is literally said (the 8 pieces and their
three edge lengths a/a/a, a/a/b (x3), a/b/b (x3), b/b/b).

Timing correspondence table (t_local = t_absolute - 647.11):

start_abs | end_abs | local_start | local_end | spoken cue (verbatim whisper) | visual action
647.11 | 651.03 | 0.00  | 3.92  | "By the way, we could continue this with a cube over here."              | Write MathTex("(a+b)^3") (title, board)
651.37 | 661.01 | 4.26  | 13.90 | "Namely, it turns out that a plus b cubed is a cubed plus 3a squared b plus 3ab squared plus b cubed." | TransformMatchingTex -> "(a+b)^3 = a^3+3a^2b+3ab^2+b^3" (board)
661.61 | 670.09 | 14.50 | 22.98 | "And again, if we wanted to, and we won't take the time here, but if we wanted to, we could now draw a cube whose side is a plus b." | Create outer cube wireframe (ILLUSTRATIVE, not on board), Write side label "a+b"
670.57 | 675.25 | 23.46 | 28.14 | "Namely, we could take the same diagram that we had before and now make a third dimension to it." | Create internal grid lines -> 2x2x2 subdivided wireframe (ILLUSTRATIVE)
675.25 | 677.51 | 28.14 | 30.40 | "And if you did that, you would see what?"                               | Indicate(cube wireframe) -- rhetorical pause
678.11 | 682.39 | 31.00 | 35.28 | "That the cube whose volume is a plus b cubed is divided into eight pieces," | LaggedStart Flash at the 8 sub-cell centers (ILLUSTRATIVE)
682.87 | 684.87 | 35.76 | 37.76 | "one of size a by a by a,"                                                | Write label "a^3" at cell (a,a,a) (ILLUSTRATIVE)
685.25 | 687.67 | 38.14 | 40.56 | "three of size a by a by b,"                                              | Write 3 labels "a^2b" at the 3 (a,a,b)-type cells (ILLUSTRATIVE)
688.05 | 690.53 | 40.94 | 43.42 | "three of size a by b by b,"                                              | Write 3 labels "ab^2" at the 3 (a,b,b)-type cells (ILLUSTRATIVE)
690.89 | 693.75 | 43.78 | 46.64 | "and one of size b by b by b."                                            | Write label "b^3" at cell (b,b,b) (ILLUSTRATIVE)
694.55 | 697.69 | 47.44 | 50.58 | "Again, the picture is a tremendous visual aid."                         | Indicate both the equation and the labelled cube together
697.69 | 698.49 | 50.58 | 51.38 | (trailing silence before "Now, the key step is this" opens sequence 11, not treated here) | wait -> end of scene

REVISION (user request): no Flash effects and no symbols inside the cube.
Only the subdivided cube and the "a+b" brace on its left side are drawn; while
the eight pieces are enumerated (rows 31.00 - 46.64) the matching term of the
equation is highlighted instead of labelling cells.

No content beyond these words/board elements is added: the (a+b)^4
counter-example (Sec 34-35, sequence 11) is not treated here.
"""

from manim import *
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "assets"))
from charte import *
import numpy as np


class Lecture1Seg10(Scene):
    def construct(self):
        full_eq = formula("(a+b)^3", "=", "a^3", "+", "3a^2b", "+", "3ab^2", "+", "b^3",
                          size=F_MAIN)
        full_eq.to_edge(UP, buff=0.4)

        # 0.00 -> 3.92: "...we could continue this with a cube over here."
        lhs = full_eq[0].copy().set_x(0)
        self.play(Write(lhs), run_time=3.92)
        self.wait(4.26 - 3.92)

        # 4.26 -> 13.90: "...a plus b cubed is a cubed plus 3a squared b ..."
        self.play(lhs.animate.move_to(full_eq[0]), run_time=1.0)
        self.play(Write(full_eq[1:]), run_time=13.90 - 4.26 - 1.0)
        self.remove(lhs)
        self.add(full_eq)
        result_box = boxed(full_eq)
        self.play(Create(result_box), run_time=14.50 - 13.90)

        # Illustrative sketch (not on the board): oblique 2x2x2 cube.
        a_len, b_len = 2.2, 1.4
        positions = [0.0, a_len, a_len + b_len]
        ez_dir = np.array([0.75, 0.5, 0.0])
        ez_dir = ez_dir / np.linalg.norm(ez_dir)
        depth = [0.55 * p for p in positions]
        origin = np.array([-2.5, -2.75, 0.0])

        def pt(i, j, k):
            return origin + positions[i] * RIGHT + positions[j] * UP + depth[k] * ez_dir

        # 14.50 -> 22.98: "...draw a cube whose side is a plus b."
        outer_edges = VGroup()
        for u in (0, 2):
            for v in (0, 2):
                for p, q in ((pt(0, u, v), pt(2, u, v)),
                             (pt(u, 0, v), pt(u, 2, v)),
                             (pt(u, v, 0), pt(u, v, 2))):
                    outer_edges.add(Line(p, q, color=INK, stroke_width=W_CURVE))
        side_brace = Brace(Line(pt(0, 0, 0), pt(0, 2, 0)), LEFT, buff=0.15)
        side_label = formula("a+b").next_to(side_brace, LEFT, buff=0.15)
        self.play(
            Create(outer_edges),
            GrowFromCenter(side_brace),
            Write(side_label),
            run_time=22.98 - 14.50,
        )
        self.wait(23.46 - 22.98)

        # 23.46 -> 28.14: "...make a third dimension to it."
        # Internal subdivision lines only (the outline is already drawn).
        grid_edges = VGroup()
        for j in range(3):
            for k in range(3):
                for i in range(2):
                    for idx0, idx1 in (((i, j, k), (i + 1, j, k)),
                                       ((j, i, k), (j, i + 1, k)),
                                       ((j, k, i), (j, k, i + 1))):
                        if j == 1 or k == 1:
                            grid_edges.add(Line(pt(*idx0), pt(*idx1), color=MUTED,
                                                stroke_width=W_BUILD))
        self.play(Create(grid_edges), run_time=28.14 - 23.46)
        cube_group = VGroup(outer_edges, grid_edges, side_brace, side_label)

        # 28.14 -> 30.40: "And if you did that, you would see what?"
        self.play(Indicate(cube_group, scale_factor=1.03, color=BUILD), run_time=30.40 - 28.14)
        self.wait(31.00 - 30.40)

        # 31.00 -> 35.28: "...the cube ... is divided into eight pieces,"
        self.play(Indicate(grid_edges, scale_factor=1.0, color=BUILD), run_time=35.28 - 31.00)
        self.wait(35.76 - 35.28)

        # 35.76 -> 46.64: the four kinds of pieces, shown on the equation.
        for term, start, end, nxt in (
            (full_eq[2], 35.76, 37.76, 38.14),
            (full_eq[4], 38.14, 40.56, 40.94),
            (full_eq[6], 40.94, 43.42, 43.78),
            (full_eq[8], 43.78, 46.64, 47.44),
        ):
            self.play(Indicate(term, scale_factor=1.15, color=BUILD), run_time=end - start)
            self.wait(nxt - end)

        # 47.44 -> 50.58: "Again, the picture is a tremendous visual aid."
        self.play(
            Indicate(full_eq, scale_factor=1.03, color=BUILD),
            Indicate(cube_group, scale_factor=1.03, color=BUILD),
            run_time=50.58 - 47.44,
        )
        self.wait(51.38 - 50.58)
