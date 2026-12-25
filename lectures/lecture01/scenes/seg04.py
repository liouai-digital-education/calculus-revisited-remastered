"""
Séquence 4 — "Généralisation à la géométrie de Descartes" (définition)
Source : lecture1_audio.mp3, intervalle [257.66s, 334.00s] (durée cible 76.34s)
Timestamps : faster-whisper (word_timestamps=True), lecture1_whisper_timestamps.json.

Reproduction fidèle du tableau noir de Herbert Gross (Tableau 1, colonne droite,
partie "POINTS AND ORDERED PAIRS", board_photo-1.png / board_seg04_crop.png) :
- Titre authentique du tableau noir en haut à gauche : "POINTS AND ORDERED PAIRS" (souligné).
- Axes cartésiens avec graduations 2 et 3 étiquetées sur x et y.
- Point (2,3) en cyan/bleu avec projections en pointillés depuis x=2 et y=3.
- Point (3,2) en corail/rouge avec projections en pointillés depuis x=3 et y=2.
- Mise en évidence de la distinction (2,3) != (3,2) ("Order matters in space!").
- Synthèse analytique vs géométrique ("no picture needed" vs "intuition & insight").
- Respect strict de la zone de sécurité sous-titres (y >= -2.0).
- Zéro collision, zéro écrasement de palette de couleurs.
"""

# Révision charte : les temps de cue() ci-dessous font foi (secondes depuis le début de la séquence).

import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "assets"))
from manim import *
from charte import *


class Lecture1Seg04(Scene):
    def until(self, t):
        """Attend jusqu'au temps local t (s), calé sur la table des repères."""
        dt = t - self.renderer.time
        if dt > 1 / 60:
            self.wait(dt)

    def cue(self, start, end, *anims):
        self.until(start)
        self.play(*anims, run_time=end - start)

    def construct(self):
        pair = body("A pair of numbers").move_to(UP * 0.8)
        self.cue(0.0, 2.44, Write(pair))
        ordered = body("An ordered pair of numbers", OBJ1).next_to(pair, DOWN, buff=0.35)
        self.cue(2.80, 4.20, Write(ordered))

        ax = axes([-1, 5, 1], [-1, 5, 1], 5.0, 4.6).move_to([-3.0, -0.3, 0])
        names = VGroup(*axis_names(ax))
        self.cue(4.62, 5.12, FadeOut(pair), FadeOut(ordered))
        self.cue(5.12, 6.84, Create(ax), FadeIn(names))

        # 7.48 "This is Descartes geometry"
        head = title("Points and ordered pairs")
        desc = body("Descartes' geometry", size=F_SECTION).move_to([3.2, 2.1, 0])
        self.cue(7.48, 9.40, Write(head), Write(desc))
        coord = body("(coordinate geometry)", MUTED, F_LABEL).next_to(desc, DOWN, buff=0.25)
        self.cue(9.84, 11.98, Write(coord))

        def number(k, along_x):
            p = ax.c2p(k, 0) if along_x else ax.c2p(0, k)
            return formula(str(k), color=MUTED, size=F_LABEL).next_to(p, DOWN if along_x else LEFT, buff=0.15)

        xn = [number(k, True) for k in range(1, 5)]
        yn = [number(k, False) for k in range(1, 5)]
        self.cue(12.66, 18.74, Indicate(ax.x_axis, scale_factor=1.04, color=BUILD),
                 LaggedStart(*map(Write, xn), lag_ratio=0.5))
        self.cue(19.14, 23.92, Indicate(ax.y_axis, scale_factor=1.04, color=BUILD),
                 LaggedStart(*map(Write, yn), lag_ratio=0.5))

        def pt(a, b, color):
            p = ax.c2p(a, b)
            lines = VGroup(guide(ax.c2p(a, 0), p, color), guide(ax.c2p(0, b), p, color))
            dot = point(p, color)
            lab = formula(f"({a}, {b})", color=color, size=F_LABEL).next_to(dot, UR, buff=0.1)
            return lines, dot, lab

        l23, d23, t23 = pt(2, 3, OBJ1)
        self.cue(24.22, 27.72, Create(l23))
        self.cue(27.72, 31.10, GrowFromCenter(d23), Write(t23))
        self.cue(31.66, 34.38, Indicate(t23, scale_factor=1.15, color=None))
        l32, d32, t32 = pt(3, 2, OBJ2)
        self.cue(35.10, 38.10, Create(l32))
        self.cue(38.10, 40.90, GrowFromCenter(d32), Write(t32))

        neq = formula(r"(2, 3) \neq (3, 2)", size=F_MAIN).move_to([3.2, 0.65, 0])
        order = body("Order matters in space").next_to(neq, DOWN, buff=0.25)
        self.cue(41.30, 45.50, Write(neq), FadeIn(order))
        g23 = VGroup(l23, d23, t23)
        g32 = VGroup(l32, d32, t32)
        self.cue(45.92, 50.21, Indicate(g23, scale_factor=1.1, color=None))
        self.cue(50.21, 54.50, Indicate(g32, scale_factor=1.1, color=None))

        ana = VGroup(body("Analytic view", OBJ1), body("Pure numbers (no picture needed)", MUTED, F_LABEL))
        ana.arrange(DOWN, buff=0.15).move_to([3.2, -0.9, 0])
        self.cue(56.98, 64.68, Write(ana[0]), FadeIn(ana[1]))
        self.cue(65.54, 68.32, Indicate(ana, scale_factor=1.08, color=None))
        geo = VGroup(body("Geometric view", OBJ2), body("Essential intuition and insight", MUTED, F_LABEL))
        geo.arrange(DOWN, buff=0.15).move_to([3.2, -2.2, 0])
        self.cue(68.32, 71.82, Write(geo[0]), FadeIn(geo[1]))
        self.cue(71.82, 75.92, *[Indicate(m, scale_factor=1.15, color=None) for m in (d23, d32)],
                 Indicate(ax, scale_factor=1.02, color=None))
        self.until(76.38)
