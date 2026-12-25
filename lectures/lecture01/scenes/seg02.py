"""
Séquence 2 — "Exemple d'accroche — profits rose" (motivation par l'usage courant)
Source : lecture1_audio.mp3, intervalle [74.79s, 135.45s] (durée cible 60.66s)
Timestamps : faster-whisper (word_timestamps=True), lecture1_whisper_timestamps.json
(mêmes fichiers que la séquence 1). La borne de fin (135.45s) correspond au début
du mot "Or" qui ouvre la transition vers la séquence 3 ("Or as a case in point,
consider the problem of 5 divided by 3...", non traité ici).

Support tableau réutilisé (Tableau 1, colonne gauche, lecture1_photos.pdf p.1,
image du haut) : titre "ANALYTIC GEOMETRY", mot "PROFITS" souligné, petit
graphe avec axe vertical P, axe horizontal "time", et une flèche montante
partant de l'origine. Rien d'autre n'est repris de ce tableau ici : la partie
basse (5÷3, 6÷3, droite graduée) appartient à la séquence 3, et le dictionnaire
"greater than / increasing / rising" de la colonne droite appartient à
l'étape 5 du plan (tableau différent, plus tardif) — on ne le redessine pas,
mais les DEUX MOTS PARLÉS "increasing" et "rising" sont bien écrits ici car
c'est exactement le moment où le professeur les prononce et les met en regard
(§9-11 du transcript).

Table de correspondance repère parlé -> action visuelle
(t_local = t_absolu - 74.79) :

start_abs | end_abs | local_start | local_end | cue parlé (verbatim whisper)                                                   | action visuelle
74.79     | 77.57   | 0.00        | 2.78      | "Consider, for example, the businessman who says,"                            | Write Text("The businessman says:")
78.19     | 79.17   | 3.40        | 4.38      | "profits rose."                                                                | Write Text('"Profits rose."') (citation)
80.73     | 81.55   | 5.94        | 6.76      | "Profits rose." (répété)                                                       | Indicate(citation)
81.55     | 86.95   | 6.76        | 12.16     | "Now, profits don't rise unless the safe blows up or something like this."     | FadeOut(intro+citation) puis silence (blague, pas de nouveau contenu)
86.95     | 90.87   | 12.16       | 16.08     | "What profits do is they increase or they decrease."                          | Write VGroup("increase", "decrease")
91.61     | 96.61   | 16.82       | 21.82     | "The reason...profits are increasing,"                                        | FadeOut(increase/decrease) puis Write Text("increasing") au mot exact
97.07     | 100.23  | 22.28       | 25.44     | "if we are plotting profit in terms of time,"                                  | Create(axes) avec labels P (vertical) et time (horizontal)
100.67    | 106.15  | 25.88       | 31.36     | "the resulting graph shows a rising tendency."                                 | Create(flèche montante) sur les axes
106.57    | 108.21  | 31.78       | 33.26     | "As the profit increases,"                                                     | Indicate(flèche)
108.67    | 109.95  | 33.88       | 35.16     | "the curve rises."                                                             | Write Text("rising") à côté de la flèche
110.75    | 114.61  | 35.96       | 39.60     | "And in other words then, we begin to establish the feeling that we can"       | silence
114.61    | 120.11  | 39.60       | 44.64     | "identify the analytic term increasing with the geometric term rising."       | GrowArrow(flèche reliant "increasing" et "rising") puis Indicate(les deux mots)
120.49    | 134.97  | 45.70       | 60.18     | "And this identification...mathematics curriculum."                           | Indicate(groupe complet) puis silence
134.97    | 135.45  | 60.18       | 60.66     | (silence avant "Or as a case in point, consider the problem of 5 divided by 3")| wait -> fin de la scène, juste avant la séquence 3

Aucun contenu au-delà de ces mots n'est ajouté : ni la partie "5÷3, 6÷3" du
Tableau 1 (séquence 3), ni le dictionnaire complet "greater than/increasing/
rising" de la colonne droite (étape 5, plus tardive) ; seul le graphe P vs
time et les deux mots isolés "increasing"/"rising" effectivement prononcés
ici sont reconstitués.
"""

# Révision charte : les temps de cue() ci-dessous font foi (secondes depuis le début de la séquence).

import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "assets"))
from manim import *
from charte import *


class Lecture1Seg02(Scene):
    def until(self, t):
        """Attend jusqu'au temps local t (s), calé sur la table des repères."""
        dt = t - self.renderer.time
        if dt > 1 / 60:
            self.wait(dt)

    def cue(self, start, end, *anims):
        self.until(start)
        self.play(*anims, run_time=end - start)

    def construct(self):
        intro = body("The businessman says:", size=F_SECTION).move_to(UP * 1.2)
        self.cue(0.0, 2.78, Write(intro))
        quote = body("``Profits rose''", size=F_MAIN).next_to(intro, DOWN, buff=0.6)
        self.cue(3.40, 4.38, Write(quote))
        self.cue(5.94, 6.76, Indicate(quote, scale_factor=1.1, color=BUILD))
        self.cue(6.76, 7.36, FadeOut(intro), FadeOut(quote))

        # 12.16 "they increase or they decrease"
        pair = VGroup(body("Increase", OBJ1, F_MAIN), body("Decrease", OBJ1, F_MAIN)).arrange(RIGHT, buff=1.4)
        self.cue(12.16, 16.08, Write(pair))
        self.cue(16.82, 17.32, FadeOut(pair))

        increasing = body("Increasing", OBJ1, F_MAIN).move_to(LEFT * 3.2 + UP * 2.6)
        rising = body("Rising", OBJ2, F_MAIN).move_to(RIGHT * 3.2 + UP * 2.6)
        self.cue(21.28, 21.82, Write(increasing))

        # 22.28 "if we are plotting profit in terms of time"
        ax = axes([0, 5, 1], [0, 4, 1], 5.6, 3.6).move_to(DOWN * 0.7)
        lx, ly = axis_names(ax, r"\text{Time}", r"\text{Profits}")
        self.cue(22.28, 25.44, Create(ax), Write(lx), Write(ly))

        # 25.88 "the resulting graph shows a rising tendency" : arc de parabole, de gauche à droite
        curve = ax.plot(lambda x: 0.17 * x ** 2, x_range=[0, 4.6], color=OBJ2, stroke_width=W_CURVE)
        self.cue(25.88, 31.36, Create(curve, rate_func=linear))
        self.cue(31.78, 33.26, Indicate(curve, scale_factor=1.0, color=BUILD))
        self.cue(33.88, 35.16, Write(rising))

        # 39.60 "identify the analytic term increasing with the geometric term rising"
        arrow = link(increasing.get_right(), rising.get_left())
        self.cue(39.60, 42.96, GrowArrow(arrow))
        words = VGroup(increasing, arrow, rising)
        self.cue(42.96, 45.32, Indicate(words, scale_factor=1.05, color=None))
        self.cue(45.70, 46.70, Indicate(VGroup(curve, words), scale_factor=1.03, color=None))
        self.until(60.66)
