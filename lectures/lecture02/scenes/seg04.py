"""
Lecture 2, sequences 5-6 - Domain, range, image C = f(A), and the element notation f(a) = b.
Board 1 (left half, lower part): work/boards/tableau1.png.
Source: work/audio.mp3, [244.88 s, 398.12 s], target duration 153.24 s.
Times below are local: t_local = t_abs - 244.88 (faster-whisper word timestamps, work/timestamps.json).

local   | abs     | spoken cue                                                   | visual action
  0.00  | 244.88  | "By the way, this leads in the literature to three ... terms"| final state of seg03 on screen
  0.56  | 245.44  | "this leads ..."                                             | Definition box slides left over the diagram, ring fades,
        |         |                                                              | unhit middle element of B slides right (frees room for C)
  6.52  | 251.40  | "One of these is the set A itself"                           | Indicate A
 11.28  | 256.16  | "the domain of f."                                           | Write "A = domain of f"
 16.18  | 261.06  | "this is what f is defined on."                              | Indicate the elements of A
 18.68  | 263.56  | "The domain is the set A over here."                         | Indicate circle A
 25.96  | 270.84  | "one just writes D-O-N with an f"                            | Write "dom f"
 28.10  | 272.98  | "or D-O-M with a subscript"                                  | FadeIn muted dom_f (spoken only)
 29.90  | 274.78  | "or a capital D with a subscript f"                          | FadeIn muted D_f (spoken only)
 35.58  | 280.46  | "but for our purposes"                                       | FadeOut the muted alternatives
 37.64  | 282.52  | "the domain of f is, it's the set A."                        | Indicate "A = domain of f"
 40.46  | 285.34  | "the set on which f operates to assign values."              | Indicate the arrows
 47.36  | 292.24  | "the set B"                                                  | Indicate B
 52.36  | 297.24  | "is called the range of f."                                  | Write "B = range of f"
 61.72  | 306.60  | "as you look at the range of f"                              | Indicate circle B
 65.90  | 310.78  | "this little element over here is kind of out of place"      | Indicate the unhit elements of B (red)
 72.80  | 317.68  | "let me just circle this. Let me call this the set C"        | Create the curve C around the hit elements, label C
 79.00  | 323.88  | "C describes much better what f does to A than B"            | Indicate C
 84.48  | 329.36  | "each of the elements in C is used up"                       | Indicate the two hit elements
 87.52  | 332.40  | "as being the image of at least one element in A."           | Indicate the arrows
 91.82  | 336.70  | "we could have deleted this element"                         | Indicate the unhit elements (red)
105.66  | 350.54  | "that's called the image of f."                              | Write "C = Image of f"
109.34  | 354.22  | "image versus range."                                        | Indicate "Image", then "range"
110.76  | 355.64  | "Image is the part that's actually used up by f"             | Indicate C (figure)
118.46  | 363.34  | "you use the same f as ... for the function"                 | Write "= f"
121.16  | 366.04  | "and then a capital A in parentheses"                        | Write "(A)"
124.50  | 369.38  | "a set of all things of the form f of x, where x is in A."   | Write muted gloss "the set of all f(x), x in A"
130.24  | 375.12  | "In other words, again, the standard notation"               | Gold box around "C = Image of f = f(A)"
134.18  | 379.06  | "if we call this element here a"                             | Indicate a
136.40  | 381.28  | "and this element here b,"                                   | Indicate b
141.54  | 386.42  | "that a was mapped into b"                                   | Indicate arrow a -> b, Write "a -f-> b"
145.56  | 390.44  | "by the function f, or the rule f,"                          | Indicate f over the arrow
149.32  | 394.20  | "f of a equals b."                                           | Write "f(a) = b", then gold box
153.24  | 398.12  | (start of segment 05: "Now, in ...")                         | end

Differences from the board (to report):
- C is drawn as a green ellipse with a label "C" inside it; on the board the hit part is circled.
- "dom_f" and "D_f" are spoken only (shown muted, then removed). The gloss
  "the set of all f(x), x in A" is a quotation of the speech, not on the board.
- Text placed in a right column (board: below the diagram).

Revised after review (2026-12-24); this overrides the table above:
- abbreviations of "domain of f" stacked under the first line, each starting with "=";
- labels a, then b, appear when spoken; no box around "C = Image of f = f(A)" nor "f(a) = b";
- the definition no longer moves (already above the diagram since seg02).
"""

import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "assets"))
from manim import *
from charte import *

T0 = 244.88         # absolute start of the sequence in audio.mp3
DURATION = 153.24   # 398.12 - 244.88


def fn_arrow(start, end, color=OBJ1, angle=-0.35):
    """Fleche courbe (bombee vers le haut) d'un element de A vers un element de B."""
    return CurvedArrow(start, end, angle=angle, color=color, stroke_width=3, tip_length=0.18)


class Lecture02Seg04(Scene):
    def until(self, t):
        """Attend jusqu'au temps local t (s), cale sur la table des reperes."""
        dt = t - self.renderer.time
        if dt > 1 / 60:
            self.wait(dt)

    def cue(self, start, end, *anims):
        self.until(start)
        self.play(*anims, run_time=end - start)

    def construct(self):
        # ---- Final state of seg03 ----
        prev = final_state(__file__, 3)
        self.add(*prev.mobjects)
        k = prev.keep
        cb, circ_a, circ_b, lab_a, lab_b = k.cb, k.circ_a, k.circ_b, k.lab_a, k.lab_b
        dots_a, arrows, hit, unhit = k.dots_a, k.arrows, k.hit, k.surplus
        # labels a, b: shown only when spoken (379.06, 381.28)
        lab_ea = formula("a", size=F_LABEL).next_to(dots_a[2], LEFT, buff=0.15)
        lab_eb = formula("b", size=F_LABEL).next_to(hit[1], RIGHT, buff=0.15)

        # 245.44 "this leads in the literature to three different terms"
        self.cue(0.56, 1.06, FadeOut(k.ring))

        x0 = 2.1    # left edge of the right column

        def at_left(m, y):
            m.move_to(np.array([0, y, 0])).align_to(np.array([x0, 0, 0]), LEFT)
            return m

        # ---- Domain ----
        # 251.40 "One of these is the set A itself"
        self.cue(6.52, 7.52, Indicate(lab_a, color=BUILD, scale_factor=1.4))
        dom = at_left(Tex(r"$A$ = domain of $f$", font_size=F_BODY, color=INK), 2.2)
        # 256.16 "the domain of f."
        self.cue(11.28, 12.78, Write(dom))
        # 261.06 "this is what f is defined on."
        self.cue(16.18, 17.98, LaggedStart(*[Indicate(d, color=OBJ1, scale_factor=1.8) for d in dots_a],
                                           lag_ratio=0.3))
        # 263.56 "The domain is the set A over here."
        self.cue(18.68, 19.98, Indicate(VGroup(circ_a, lab_a), color=BUILD, scale_factor=1.05))

        # Abbreviations, one under the other, "=" aligned under the "=" of the first line
        def abbreviation(tex, above, color):
            m = MathTex("=", tex, font_size=F_BODY, color=color).next_to(above, DOWN, buff=0.2)
            return m.align_to(dom[0][1], LEFT)
        domf = abbreviation(r"\mathrm{dom}\ f", dom, INK)
        alt1 = abbreviation(r"\mathrm{dom}_f", domf, MUTED)
        alt2 = abbreviation(r"D_f", alt1, MUTED)
        # 270.84 "one just writes D-O-N with an f"
        self.cue(25.96, 27.26, Write(domf))
        # 272.98 "or D-O-M with a subscript"
        self.cue(28.10, 28.60, FadeIn(alt1))
        # 274.78 "or a capital D with a subscript f"
        self.cue(29.90, 30.40, FadeIn(alt2))
        # 280.46 "but for our purposes"
        self.cue(35.58, 36.08, FadeOut(VGroup(alt1, alt2)))
        # 282.52 "the domain of f is, it's the set A."
        self.cue(37.64, 38.64, Indicate(dom, color=BUILD, scale_factor=1.08))
        # 285.34 "It's the set on which f operates to assign values."
        self.cue(40.46, 42.46, Indicate(arrows, color=OBJ1, scale_factor=1.05))

        # ---- Range ----
        # 292.24 "the set B"
        self.cue(47.36, 48.26, Indicate(lab_b, color=BUILD, scale_factor=1.4))
        rng = at_left(Tex(r"$B$ = range of $f$", font_size=F_BODY, color=INK), 0.95)
        # 297.24 "is called the range of f."
        self.cue(52.36, 53.86, Write(rng))

        # ---- Image ----
        # 306.60 "as you look at the range of f"
        self.cue(61.72, 63.04, Indicate(VGroup(circ_b, lab_b), color=BUILD, scale_factor=1.05))
        # 310.78 "this little element over here is kind of out of place"
        self.cue(65.90, 67.40, Indicate(unhit, color=WRONG, scale_factor=1.8))

        c_curve = Ellipse(width=1.1, height=1.9, color=OBJ2, stroke_width=W_CURVE - 1,
                          fill_color=OBJ2, fill_opacity=0.25).move_to(cb + np.array([-0.25, -0.01, 0]))
        c_curve.set_z_index(-1)
        lab_c = formula("C", color=OBJ2, size=F_LABEL).move_to(cb + np.array([-0.25, -0.02, 0]))
        # 317.68 "let me just circle this."
        self.cue(72.80, 74.30, Create(c_curve))
        # 319.04 "let me call this the set C"
        self.cue(74.30, 74.94, FadeIn(lab_c))
        # 323.88 "C describes much better what f does to A than B"
        self.cue(79.00, 80.00, Indicate(VGroup(c_curve, lab_c), color=OBJ2, scale_factor=1.08))
        # 329.36 "each of the elements in C is used up"
        self.cue(84.48, 85.48, *[Indicate(d, color=OBJ1, scale_factor=1.8) for d in hit])
        # 332.40 "as being the image of at least one element in A."
        self.cue(87.52, 89.80, Indicate(arrows, color=OBJ1, scale_factor=1.05))
        # 336.70 "we could have deleted this element"
        self.cue(91.82, 92.82, Indicate(unhit, color=WRONG, scale_factor=1.8))

        img1 = Tex(r"$C$", r" = ", r"Image", r" of $f$", font_size=F_BODY, color=INK)
        img1[0].set_color(OBJ2)
        at_left(img1, -0.05)
        img2 = MathTex(r"=", r"f", r"(A)", font_size=F_BODY, color=INK)
        img2.next_to(img1, DOWN, buff=0.22).align_to(img1[1], LEFT)
        # 350.54 "that's called the image of f."
        self.cue(105.66, 107.16, Write(img1))
        # 354.22 "image versus range."
        self.cue(109.34, 110.56, LaggedStart(Indicate(img1[2], color=OBJ2, scale_factor=1.2),
                                             Indicate(rng[0][2:7], color=BUILD, scale_factor=1.2),
                                             lag_ratio=0.5))
        # 355.64 "Image is the part that's actually used up by f"
        self.cue(110.76, 112.26, Indicate(VGroup(c_curve, lab_c), color=OBJ2, scale_factor=1.08))
        # 363.34 "you use the same f as one uses for the function"
        self.cue(118.46, 119.46, Write(img2[0:2]))
        # 366.04 "and then a capital A in parentheses"
        self.cue(121.16, 122.16, Write(img2[2]))
        gloss = Tex(r"the set of all $f(x)$, $x\in A$", font_size=F_LABEL, color=MUTED)
        gloss.next_to(img2, DOWN, buff=0.3).align_to(img1, LEFT)
        # 369.38 "This is a set of all things of the form f of x, where x is in A."
        self.cue(124.50, 125.90, Write(gloss))
        # 375.12 "In other words, again, the standard notation"
        self.cue(130.24, 131.24, Indicate(VGroup(img1, img2), color=OBJ2, scale_factor=1.06))

        # ---- Element notation ----
        # 379.06 "if we call this element here a"
        self.cue(134.18, 135.18, Write(lab_ea), Indicate(dots_a[2], color=OBJ1, scale_factor=1.8))
        # 381.28 "and this element here b,"
        self.cue(136.40, 137.40, Write(lab_eb), Indicate(hit[1], color=OBJ1, scale_factor=1.8))
        maps = MathTex(r"a", r"\xrightarrow{\;f\;}", r"b", font_size=F_BODY, color=INK)
        maps[1].set_color(OBJ1)
        fab = MathTex(r"f(a)=b", font_size=F_BODY, color=INK)
        maps.move_to(np.array([0, -2.25, 0])).align_to(np.array([x0 + 0.1, 0, 0]), LEFT)
        fab.next_to(maps, RIGHT, buff=0.9)
        fab.shift(UP * (maps[0].get_bottom()[1] - fab[0][2].get_bottom()[1]))   # meme ligne de base
        # 386.42 "that a was mapped into b"
        self.cue(141.54, 143.04, Indicate(arrows[2], color=OBJ1, scale_factor=1.1), Write(maps))
        # 390.44 "by the function f, or the rule f,"
        self.cue(145.56, 146.56, Indicate(maps[1], color=OBJ1, scale_factor=1.2))
        # 394.20 "we often write that as f of a equals b."
        self.cue(149.32, 150.72, Write(fab))
        self.head = prev.head
        self.keep = SimpleNamespace(**{**vars(k), "c_curve": c_curve, "lab_c": lab_c, "img1": img1, "rng": rng})

        self.until(DURATION)
