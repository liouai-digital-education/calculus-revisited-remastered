"""
Sequence 6 -- "Return to the function s = 16t^2" (worked example, input/output
machine).
Source: lecture1_audio.mp3, interval [382.76s, 437.76s] (target duration
55.00s; actual cut duration 54.98s, see manim/seg06_audio_cut.mp3).
Timestamps: faster-whisper (word_timestamps=True),
lecture1_whisper_timestamps.json (same files as sequences 1-5).

Start bound (382.76s) = start of the word "Let's" opening "Let's return to
our friend of the first lecture, s equals 16t squared". This bound is
exactly the end of sequence 5 (see lecture1_seg05.py, last line: wait
381.18 -> 382.76 before "Let's").

End bound (437.76s) = start of the word "By" opening "By the way, there's no
reason why the input has to be a single number", which is the first sentence
of sequence 7 (generalization to an ordered-pair input / volume machine,
Sec 25-27 of lecture1_analysis_english.md). Everything strictly before that
word belongs to sequence 6 (Sec 21-24: recall of s = 16t^2 as a "distance
machine", then the oral argument for why pictures/graphs are not necessary
to understand a function, and finally why they are nonetheless useful to see
"at a glance" what is happening -- rising/falling, increasing/decreasing).

Board content reused (Board 2 / bottom photo of lecture1_photos.pdf page 1,
top-left panel, verified directly on the photo rendered via
`pdftoppm -png -r 200`): the board shows EXACTLY:
    s = 16t^2
    t --> [distance machine] --> 16t^2
    input                        output
(box labelled "distance machine", arrow in labelled "t" / "input", arrow out
labelled "16t^2" / "output"). This is reproduced faithfully below; no extra
diagram elements (no axes, no extra labels) are invented, since none are
visible on this board panel for this sequence.

Timing correspondence table (t_local = t_absolute - 382.76):

start_abs | end_abs | local_start | local_end | spoken cue (verbatim whisper)                                              | visual action
382.76    | 385.50  | 0.00        | 2.74      | "Let's return to our friend of the first lecture,"                        | Write Title("Retour a s = 16t^2")
385.50    | 386.72  | 2.74        | 3.96      | "s equals"                                                                 | Write MathTex("s = ") (left part of equation)
386.72    | 388.04  | 3.96        | 5.28      | "16t squared."                                                             | Write MathTex("16t^2") completing the equation
388.84    | 392.50  | 6.08        | 9.74      | "We can think of a distance machine being the function"                   | Create Rectangle + Write Text("distance machine") inside it
392.50    | 393.82  | 9.74        | 11.06     | "where the input will be time"                                            | Write Arrow(in) + Text("t") / Text("input")
393.82    | 400.28  | 11.06       | 17.52     | "and the output will be what?" (pause, rhetorical question)               | silence (arrow out not yet drawn, suspense before the answer)
400.56    | 403.54  | 17.80       | 20.78     | "The square of the input multiplied by 16."                               | Create Arrow(out) + Write Text("16t^2") / Text("output")
404.10    | 408.38  | 21.34       | 25.62     | "Observe that from this, I do not have to have any"                       | Indicate(machine diagram) -- emphasize the machine alone suffices
408.38    | 410.80  | 25.62       | 28.04     | "picture to understand what's happening here."                            | silence (statement continues, diagram already fully shown)
411.44    | 413.28  | 28.68       | 30.52     | "Namely, I can measure an input, measure an output, and"                  | Indicate(t / input label), then Indicate(16t^2 / output label)
415.76    | 417.92  | 33.00       | 35.16     | "observe analytically what is happening."                                 | Indicate(MathTex("s = 16t^2")) -- the analytic relation
418.42    | 422.44  | 35.66       | 39.68     | "However, as we saw last time, our graph sort of shows us"                | FadeIn(small parabola sketch, axes labelled t/s) -- callback to lecture 1's graph
422.44    | 425.10  | 39.68       | 42.34     | "at a glance what seems to be happening, that we can"                     | silence (graph already visible, sentence continues)
425.78    | 429.12  | 43.02       | 46.36     | "identify rising and falling with increasing and"                        | Write Text("rising / falling") near the curve
429.12    | 431.30  | 46.36       | 48.54     | "decreasing and things of this type."                                     | Write Text("increasing / decreasing") near the curve
431.83    | 434.98  | 49.07       | 52.22     | "We will explore this, of course, in much more detail as"                | Indicate(whole scene, scale_factor=1.03) -- closing gesture
434.98    | 437.06  | 52.22       | 54.30     | "we continue in our course."                                              | silence, hold picture
437.06    | 437.76  | 54.30       | 55.00     | (silence before "By the way..." opens sequence 7, not treated here)       | wait -> end of scene

No content beyond these words is added: the ordered-pair / volume-machine
generalization (Sec 25-27, sequence 7) is not treated here.
"""

# Révision charte : les temps de cue() ci-dessous font foi (secondes depuis le début de la séquence).

import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "assets"))
from manim import *
from charte import *


class Lecture1Seg06(Scene):
    def until(self, t):
        """Attend jusqu'au temps local t (s), calé sur la table des repères."""
        dt = t - self.renderer.time
        if dt > 1 / 60:
            self.wait(dt)

    def cue(self, start, end, *anims):
        self.until(start)
        self.play(*anims, run_time=end - start)

    def construct(self):
        head = title(r"Return to $s = 16t^2$")
        self.cue(0.0, 2.74, Write(head))
        eq = formula("s", "=", "16t^2", size=F_MAIN).move_to(UP * 1.95)
        self.cue(2.74, 3.96, Write(eq[0]), Write(eq[1]))
        self.cue(3.96, 5.28, Write(eq[2]))

        box = Rectangle(width=3.8, height=1.2, color=INK, stroke_width=W_FRAME).move_to(DOWN * 0.4)
        name = body("Distance machine").move_to(box)
        self.cue(6.08, 9.74, Create(box), Write(name))

        arrow_in = link(box.get_left() + LEFT * 2.0, box.get_left()).put_start_and_end_on(
            box.get_left() + LEFT * 1.8, box.get_left())
        t_lab = formula("t").next_to(arrow_in, UP, buff=0.25)
        in_lab = body("Input", MUTED, F_LABEL).next_to(arrow_in, DOWN, buff=0.25)
        self.cue(9.74, 11.06, Create(arrow_in), Write(t_lab), Write(in_lab))

        arrow_out = arrow_in.copy().shift(RIGHT * (box.width + 1.8))
        out = formula("16t^2").next_to(arrow_out, UP, buff=0.25)
        out_lab = body("Output", MUTED, F_LABEL).next_to(arrow_out, DOWN, buff=0.25)
        self.cue(17.80, 20.78, Create(arrow_out), Write(out), Write(out_lab))

        machine = VGroup(box, name, arrow_in, t_lab, in_lab, arrow_out, out, out_lab)
        self.cue(21.34, 25.62, Indicate(machine, scale_factor=1.05, color=None))
        self.cue(28.68, 29.34, Indicate(VGroup(t_lab, in_lab), scale_factor=1.15, color=BUILD))
        self.cue(29.34, 30.00, Indicate(VGroup(out, out_lab), scale_factor=1.15, color=BUILD))
        # 0:30 (demande) : la machine disparaît
        self.cue(30.00, 30.50, FadeOut(machine))
        self.cue(33.00, 34.00, Indicate(eq, scale_factor=1.1, color=BUILD))

        # 0:35 (demande) : tracé de la parabole au centre
        ax = axes([0, 2.25, 0.5], [0, 72, 16], 4.4, 3.6).move_to(DOWN * 0.8)
        names = VGroup(*axis_names(ax, "t", "s"))
        curve = ax.plot(lambda t: 16 * t ** 2, x_range=[0, 2], color=INK, stroke_width=W_CURVE)
        self.cue(34.00, 35.00, Create(ax), FadeIn(names))
        self.cue(35.00, 39.68, Create(curve, rate_func=linear))

        rising = body("Rising / falling", OBJ2).move_to([4.5, -0.2, 0])
        self.cue(43.02, 46.36, Write(rising))
        incr = body("Increasing / decreasing", OBJ1).move_to([4.5, -1.2, 0])
        self.cue(46.36, 48.54, Write(incr))
        self.cue(49.07, 52.22, Indicate(VGroup(head, eq, ax, names, curve, rising, incr),
                                        scale_factor=1.03, color=None))
        self.until(55.03)
