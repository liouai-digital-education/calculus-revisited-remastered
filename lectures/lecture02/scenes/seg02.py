"""
Lecture 2, sequences 2-3 - Set-theoretic definition of a function, and the
well-definedness caveat. Board 1 (left half): work/boards/tableau1.png.
Source: work/audio.mp3, [91.80 s, 190.26 s], target duration 98.46 s.
Times below are local: t_local = t_abs - 91.80 (faster-whisper word timestamps, work/timestamps.json).

local  | abs     | spoken cue                                               | visual action
 0.00  |  91.80  | "We begin with a definition written this way."           | title "Functions" already on screen (continuity with seg01)
 5.00  |  96.80  | "A function f from A to B"                               | Write "f: A -> B"
11.06  | 102.86  | "means that"                                             | Write "means that"
11.64  | 103.44  | "f is a rule"                                            | Write "f is a rule" (rule underlined)
13.86  | 105.66  | "which assigns"                                          | Write "which assigns"
14.74  | 106.54  | "to each element in set A"                               | Write "to each a in A" (each underlined)
18.14  | 109.94  | "an element in set B."                                   | Write "an element b in B"
21.14  | 112.94  | "Now, of course, this may sound like ... empty words"    | Create gold box around the definition
31.16  | 122.96  | "we may visualize our sets as circles"                   | Create circles A and B + labels
34.38  | 126.18  | "The function assigns to each element of A"              | FadeIn elements of A (label a)
38.44  | 130.24  | "an element of B."                                       | FadeIn elements of B (label b)
44.48  | 136.28  | "This element"                                           | Indicate top element of A
45.30  | 137.10  | "is mapped into this element"                            | Create arrow 1
47.08  | 138.88  | "by f."                                                  | FadeIn label f
48.40  | 140.20  | "This element is mapped into this element by f,"         | Indicate + Create arrow 2
52.14  | 143.94  | "and this element is mapped into this one."              | Indicate a + Create arrow a -> b
58.70  | 150.50  | "not to read more into a definition than what's there"   | Write muted aside (right column)
66.70  | 158.50  | "f assigns to each element of A"                         | Indicate "each" in the definition
71.32  | 163.12  | "something like this to happen"                          | Dim the three valid arrows, FadeOut aside
75.88  | 167.68  | "let f send this element"                                | Indicate middle element of A (red)
77.24  | 169.04  | "into this one"                                          | Create red arrow to top element of B
78.90  | 170.70  | "and this one."                                          | Create red arrow to b
80.24  | 172.04  | "This becomes non-well-defined."                         | Cross out the two red arrows + Write "Non well-defined"
82.54  | 174.34  | "It becomes ambiguous."                                  | Write "Ambiguous"
88.56  | 180.36  | "which of two things"                                    | Indicate the two targets
97.16  | 188.96  | (end of "as our course proceeds.")                       | FadeOut red items, restore valid arrows
98.46  | 190.26  | (start of sequence 4: "Also, notice that...")            | end

Differences from the board (to report):
- Board 1's diagram is in its final state there: two arrows from A meet on one circled
  element of B and an isolated x (surplus) sits in B. Both belong to the next sequence,
  so here each of the three spoken "mapped into" arrows goes to its own element of B
  (three targets instead of the board's two + surplus).
- Elements are drawn as dots, not the board's small crosses.
- The red one-to-two arrows, the cross and the "Non well-defined"/"Ambiguous" labels are
  spoken only (not legible on the board). The muted aside is a quotation of the speech.

Revised after review (2026-12-24); this overrides the table above:
- definition and diagram share one vertical axis (x = -2); comments in the right column;
- dots only, no labels a, b (they appear in seg04 when spoken);
- the blue arrows are erased (not dimmed) before the red ones, and come back at the end.
"""

import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "assets"))
from manim import *
from charte import *

T0 = 91.80          # absolute start of the sequence in audio.mp3
DURATION = 98.46    # 190.26 - 91.80


def fn_arrow(start, end, color=OBJ1):
    """Fleche courbe (bombee vers le haut) d'un element de A vers un element de B."""
    return CurvedArrow(start, end, angle=-0.35, color=color, stroke_width=3, tip_length=0.18)


class Lecture02Seg02(Scene):
    def until(self, t):
        """Attend jusqu'au temps local t (s), cale sur la table des reperes."""
        dt = t - self.renderer.time
        if dt > 1 / 60:
            self.wait(dt)

    def cue(self, start, end, *anims):
        self.until(start)
        self.play(*anims, run_time=end - start)

    def construct(self):
        head = title("Functions")
        self.add(head)

        XD = -2.0          # axe vertical commun a la definition et au schema
        # ---- Definition (Board 1, top left) ----
        l1 = Tex(r"$f: A\to B$", r" means that", font_size=F_BODY, color=INK)
        l2 = Tex(r"$f$ is a ", r"\underline{rule}", r" which assigns", font_size=F_BODY, color=INK)
        l3 = Tex(r"to ", r"\underline{each}", r" $a\in A$", r" an element $b\in B$",
                 font_size=F_BODY, color=INK)
        definition = VGroup(l1, l2, l3).arrange(DOWN, aligned_edge=LEFT, buff=0.22)
        definition.move_to(np.array([XD, 1.6, 0]))
        frame = boxed(definition)

        # 96.80 "A function f from A to B"
        self.cue(5.00, 6.80, Write(l1[0]))
        # 102.86 "means that"
        self.cue(11.06, 11.64, Write(l1[1]))
        # 103.44 "f is a rule"
        self.cue(11.64, 12.60, Write(VGroup(l2[0], l2[1])))
        # 105.66 "which assigns"
        self.cue(13.86, 14.74, Write(l2[2]))
        # 106.54 "to each element in set A"
        self.cue(14.74, 17.80, Write(VGroup(l3[0], l3[1], l3[2])))
        # 109.94 "an element in set B."
        self.cue(18.14, 19.80, Write(l3[3]))
        # 112.94 "Now, of course, this may sound like just an empty bunch of words"
        self.cue(21.14, 22.14, Create(frame))

        # ---- Diagram (Board 1, middle left) ----
        ca, cb, r = np.array([XD - 2.0, -1.55, 0]), np.array([XD + 2.0, -1.55, 0]), 1.1
        circ_a = Circle(radius=r, color=INK, stroke_width=W_CURVE - 1).move_to(ca)
        circ_b = Circle(radius=r, color=INK, stroke_width=W_CURVE - 1).move_to(cb)
        lab_a = formula("A").next_to(circ_a, UP, buff=0.15)
        lab_b = formula("B").next_to(circ_b, UP, buff=0.15)

        pa = [ca + np.array(v) for v in ([-0.25, 0.6, 0], [-0.45, 0, 0], [-0.25, -0.62, 0])]
        pb = [cb + np.array(v) for v in ([-0.3, 0.6, 0], [-0.1, 0, 0], [-0.3, -0.62, 0])]
        dots_a = VGroup(*[point(p, INK) for p in pa])
        dots_b = VGroup(*[point(p, INK) for p in pb])

        arrows = VGroup(*[fn_arrow(pa[i] + RIGHT * 0.12, pb[i] + LEFT * 0.12) for i in range(3)])
        lab_f = formula("f", color=OBJ1).move_to((ca + cb) / 2 + UP * 1.3)

        # 122.96 "we may visualize our sets as circles"
        self.cue(31.16, 32.90, Create(circ_a), Create(circ_b), FadeIn(lab_a), FadeIn(lab_b))
        # 126.18 "The function assigns to each element of A"
        self.cue(34.38, 35.58, LaggedStart(*[FadeIn(d) for d in dots_a], lag_ratio=0.3))
        # 130.24 "an element of B."
        self.cue(38.44, 39.44, LaggedStart(*[FadeIn(d) for d in dots_b], lag_ratio=0.3))

        # 136.28 "This element is mapped into this element by f."
        self.cue(44.48, 45.30, Indicate(dots_a[0], color=OBJ1, scale_factor=1.8))
        self.cue(45.30, 46.76, Create(arrows[0]))
        self.cue(47.08, 47.58, FadeIn(lab_f))
        # 140.20 "This element is mapped into this element by f,"
        self.cue(48.40, 49.40, Indicate(dots_a[1], color=OBJ1, scale_factor=1.8))
        self.cue(49.40, 50.62, Create(arrows[1]))
        # 143.94 "and this element is mapped into this one."
        self.cue(52.14, 52.92, Indicate(dots_a[2], color=OBJ1, scale_factor=1.8))
        self.cue(52.92, 53.66, Create(arrows[2]))

        # ---- Caveat: well-definedness ----
        col_x = 4.3
        aside = body(r"Do not read more\\into a definition than\\what's already there",
                     MUTED, F_LABEL).move_to(np.array([col_x, -1.55, 0]))
        # 150.50 "not to read more into a definition than what's already there"
        self.cue(58.70, 60.20, Write(aside))
        # 158.50 "f assigns to each element of A"
        self.cue(66.70, 67.70, Indicate(l3[1], color=BUILD, scale_factor=1.2))
        # 163.12 "something like this to happen"
        self.cue(71.32, 71.82, FadeOut(arrows), FadeOut(aside))

        bad1 = fn_arrow(pa[1] + RIGHT * 0.12, pb[0] + LEFT * 0.12, WRONG)
        bad2 = CurvedArrow(pa[1] + RIGHT * 0.12, pb[2] + LEFT * 0.12, angle=0.35,
                           color=WRONG, stroke_width=3, tip_length=0.18)
        # 167.68 "let f send this element"
        self.cue(75.88, 76.88, Indicate(dots_a[1], color=WRONG, scale_factor=1.8))
        # 169.04 "into this one"
        self.cue(77.24, 78.14, Create(bad1))
        # 170.70 "and this one."
        self.cue(78.90, 79.80, Create(bad2))

        cross = Cross(VGroup(bad1, bad2), stroke_color=WRONG, stroke_width=5, scale_factor=0.3)
        cross.move_to((ca + cb) / 2)
        not_wd = body(r"$\times$ Non well-defined", WRONG).move_to(np.array([col_x, -1.2, 0]))
        ambig = body("Ambiguous", WRONG).next_to(not_wd, DOWN, buff=0.35)
        # 172.04 "This becomes non-well-defined."
        self.cue(80.24, 81.54, Create(cross), Write(not_wd))
        # 174.34 "It becomes ambiguous."
        self.cue(82.54, 83.34, Write(ambig))
        # 180.36 "which of two things"
        self.cue(88.56, 89.56, *[Indicate(d, color=WRONG, scale_factor=1.8) for d in (dots_b[0], dots_b[2])])

        # 188.96 end of "as our course proceeds." -> clean diagram for sequence 4
        self.cue(97.16, 97.66, FadeOut(VGroup(bad1, bad2, cross, not_wd, ambig)),
                 FadeIn(arrows))
        self.head = head
        self.keep = SimpleNamespace(l3=l3, definition=definition, frame=frame, ca=ca, cb=cb, circ_a=circ_a,
                                    circ_b=circ_b, lab_a=lab_a, lab_b=lab_b, pa=pa, pb=pb, dots_a=dots_a,
                                    dots_b=dots_b, arrows=arrows, lab_f=lab_f)

        self.until(DURATION)
