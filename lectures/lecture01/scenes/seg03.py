"""
Séquence 3 — "Exemple 5/3 vs 6/3" (motivation historique)
Source : seg03_audio_cut.mp3, intervalle [135.45s, 257.66s] (durée cible 122.21s)
Timestamps : faster-whisper (word_timestamps=True), lecture1_whisper_timestamps.json

Repères visuels fidèles au tableau original de Herbert Gross :
- 5 ÷ 3, 6 ÷ 3 (6 ÷ 3 souligné)
- Droite de longueur 6 avec flèche de cote <-- 6 --> et repère 2 sous la 1ère graduation
- Droite de longueur 5 avec taquets d'extrémités, flèche de cote <-- 5 --> et repère 5/3
- Respect strict de la zone de sécurité sous-titres (y >= -2.0)
- Textes 100% en anglais ("Model: Length", "numbers <-> points")
"""

# Révision charte : les temps de cue() ci-dessous font foi (secondes depuis le début de la séquence).

import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "assets"))
from manim import *
from charte import *


class Lecture1Seg03(Scene):
    def until(self, t):
        """Attend jusqu'au temps local t (s), calé sur la table des repères."""
        dt = t - self.renderer.time
        if dt > 1 / 60:
            self.wait(dt)

    def cue(self, start, end, *anims):
        self.until(start)
        self.play(*anims, run_time=end - start)

    def construct(self):
        # 3.72 "5 divided by 3" / 5.96 "6 divided by 3"
        div53 = formula(r"5 \div 3", size=F_MAIN).move_to(LEFT * 2.8 + UP * 1.0)
        div63 = formula(r"6 \div 3", size=F_MAIN).move_to(RIGHT * 2.8 + UP * 1.0)
        self.cue(3.72, 5.38, Write(div53))
        self.cue(5.96, 7.66, Write(div63))
        under = Underline(div63, color=BUILD, stroke_width=W_BUILD)
        self.cue(10.68, 11.88, Indicate(div63, scale_factor=1.1, color=None), Create(under))
        self.cue(13.72, 15.18, Indicate(div53, scale_factor=1.1, color=None))
        self.cue(15.52, 17.68, Indicate(div63, color=OBJ2, scale_factor=1.1))
        self.cue(17.96, 19.82, Indicate(div53, color=WRONG, scale_factor=1.1))

        # 20.42 "in terms of visualizing tally marks"
        def section(text):
            return body(text, size=F_SECTION).to_edge(UP, buff=0.4)

        tally_title = section("Visualizing tally marks")
        self.cue(20.42, 21.12, FadeOut(div53), FadeOut(div63), FadeOut(under))
        self.cue(21.12, 23.64, Write(tally_title))

        def stick(x, color=INK):
            return Line(DOWN * 0.45, UP * 0.45, stroke_width=W_CURVE, color=color).move_to([x, 0.3, 0])

        def two(x):
            return VGroup(stick(x - 0.12), stick(x + 0.12))

        six = [two(-4.4), two(-3.0), two(-1.6)]
        six_desc = body(r"$\checkmark$ 3 equal groups of 2 (6 tallies)", OBJ2, F_LABEL).move_to([-3.0, -0.9, 0])
        self.cue(26.08, 29.72, LaggedStart(*map(Create, six), lag_ratio=0.3), Write(six_desc))
        five = [two(1.6), two(3.0), stick(4.4, WRONG)]
        five_desc = body(r"$\times$ Cannot divide 5 into 3 equal groups", WRONG, F_LABEL).move_to([3.0, -0.9, 0])
        self.cue(30.08, 32.02, LaggedStart(*map(Create, five), lag_ratio=0.3), Write(five_desc))

        # 32.40 "as soon as we pick length as our model"
        model = section("Model: length")
        self.cue(32.40, 33.15, FadeOut(tally_title), FadeOut(VGroup(*six, *five, six_desc, five_desc)))
        self.cue(33.15, 35.15, Write(model))

        def seg(a, b, y):
            return Line([a, y, 0], [b, y, 0], stroke_width=W_CURVE, color=INK)

        def tick(x, y):
            return Line([x, y - 0.15, 0], [x, y + 0.15, 0], stroke_width=W_BUILD, color=INK)

        gen = seg(-3, 3, 0.5)
        self.cue(38.62, 41.12, Create(gen))
        ticks = VGroup(tick(-1, 0.5), tick(1, 0.5))
        self.cue(46.78, 48.78, Create(ticks))

        parts = VGroup()
        for a in (-3, -1, 1):
            brace = Brace(seg(a, a + 2, 0.5), DOWN, buff=0.2, color=MUTED)
            lab = formula(r"1/3", size=F_LABEL)
            brace.put_at_tip(lab)
            parts.add(brace, lab)
        self.cue(53.56, 55.06, Indicate(VGroup(gen, ticks), scale_factor=1.05, color=None))
        self.cue(55.06, 56.56, FadeIn(parts))
        self.cue(58.06, 59.26, FadeOut(parts))

        # 61.60 "if this line happens to be 6 units long"
        def dimension(half, y, text):
            arrow = DoubleArrow([-half, y, 0], [half, y, 0], buff=0, stroke_width=W_BUILD,
                                tip_length=0.18, color=MUTED)
            lab = formula(text)
            bg = BackgroundRectangle(lab, color=BLACK, fill_opacity=1, buff=0.12)
            return VGroup(arrow, VGroup(bg, lab).move_to(arrow))

        y6 = 1.55
        line6 = VGroup(seg(-3, 3, y6), tick(-1, y6), tick(1, y6))
        dim6 = dimension(3, y6 + 0.5, "6")
        self.cue(61.60, 63.80, ReplacementTransform(VGroup(gen, ticks), line6), Create(dim6))
        dot2 = point([-1, y6, 0], OBJ2)
        lab2 = formula("2", color=OBJ2).next_to(line6[1], DOWN, buff=0.18)
        self.cue(67.06, 68.92, FadeIn(dot2, scale=1.3), Write(lab2))

        # 72.66 "5 inches long" : segment sans traits aux extrémités
        y5 = -0.9
        line5 = VGroup(seg(-2.5, 2.5, y5), tick(-2.5 + 5 / 3, y5), tick(-2.5 + 10 / 3, y5))
        dim5 = dimension(2.5, y5 - 0.5, "5")
        self.cue(72.66, 74.52, Create(line5), Create(dim5))
        dot53 = point([-2.5 + 5 / 3, y5, 0], OBJ2)
        lab53 = formula(r"\frac{5}{3}", color=OBJ2).next_to(line5[1], UP, buff=0.18)
        self.cue(77.21, 80.43, FadeIn(dot53, scale=1.3), Write(lab53))
        self.cue(81.49, 83.29, *[Indicate(m, scale_factor=1.3, color=None) for m in (dot2, dot53)],
                 *[Indicate(m, scale_factor=1.1, color=None) for m in (lab2, lab53)])

        # 90.00 (demande) : la figure s'efface, puis le texte centré
        self.cue(90.00, 90.80, FadeOut(VGroup(line6, dim6, dot2, lab2, line5, dim5, dot53, lab53)),
                 FadeOut(model))
        summary = formula(r"\text{Numbers} \leftrightarrow \text{Points}", size=F_TITLE)
        self.cue(92.97, 95.17, Write(summary))
        self.cue(100.53, 101.93, Indicate(summary, scale_factor=1.08, color=None))
        self.cue(103.00, 104.00, summary.animate.move_to(UP * 2.0))

        # 106.9 "the name of the number line" : droite réelle
        nline = NumberLine(x_range=[-3, 3, 1], length=5.4, color=MUTED, stroke_width=W_AXIS,
                           include_tip=True, tip_width=TIP, tip_height=TIP, tick_size=0.07)
        nline.add_tip(at_start=True, tip_width=TIP, tip_length=TIP)
        nline.move_to([-3.2, -0.5, 0])
        nums = VGroup(*[formula(str(k), color=MUTED, size=F_LABEL).next_to(nline.n2p(k), DOWN, buff=0.2)
                        for k in range(-2, 3)])
        nl_label = body("Number line", OBJ2).move_to([-3.2, -2.35, 0])
        self.cue(106.90, 108.30, Create(nline), FadeIn(nums), Write(nl_label))

        # 108.41 "under the name of graphs" : arc de parabole croissant
        ax = axes([0, 4, 1], [0, 4, 1], 3.6, 2.6).move_to([3.2, -0.4, 0])
        names = VGroup(*axis_names(ax))
        curve = ax.plot(lambda x: 0.25 * x ** 2, x_range=[0, 3.8], color=OBJ2, stroke_width=W_CURVE)
        g_label = body("Graphs", OBJ2).move_to([3.2, -2.35, 0])
        self.cue(108.41, 109.21, Create(ax), FadeIn(names), Write(g_label))
        self.cue(109.21, 110.31, Create(curve, rate_func=linear))
        self.cue(110.50, 112.30, Indicate(VGroup(nl_label, g_label), scale_factor=1.08, color=None))
        # 116.13 "think of a single number as being a point on a line"
        dot = point(nline.n2p(2), OBJ1)
        self.cue(116.13, 118.13, FadeIn(dot, scale=1.5), Indicate(summary, scale_factor=1.06, color=None))
        self.until(122.07)
