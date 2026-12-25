"""
Séquence 1 — "Accroche / recadrage du titre" (motivation)
Source : lecture1_audio.mp3, intervalle [35.03s, 74.79s] (durée cible 39.76s)
Timestamps obtenus via faster-whisper (word_timestamps=True) sur l'audio complet,
sauvegardés dans lecture1_whisper_timestamps.json.

Table de correspondance repère parlé -> action visuelle
(tous les temps "local" sont exprimés en secondes depuis le début de CETTE scène,
 t_local = t_absolu - 35.03) :

start_abs | end_abs | local_start | local_end | cue parlé (verbatim whisper)                                                   | action visuelle
35.03     | 35.25   | 0.00        | 0.22      | "Hi."                                                                           | (rien, écran vide)
35.95     | 39.19   | 0.92        | 4.16      | "Our lecture for today probably should be entitled,"                           | (rien — silence visuel, on attend le mot clé)
39.63     | 40.89   | 4.60        | 5.86      | "It Should Have Been Functions,"                                               | Write Text("Functions")
41.25     | 41.59   | 6.22        | 6.56      | "But It's"                                                                     | Create(Line) barrant "Functions"
41.59     | 42.95   | 6.56        | 7.92      | "Analytic Geometry Instead,"                                                   | Write Text("Analytic Geometry") sous le titre barré
43.51     | 46.37   | 8.48        | 11.34     | "or A Picture Is Worth a Thousand Words."                                      | Write Text(sous-titre) "A Picture Is Worth a Thousand Words"
46.99     | 56.77   | 11.96       | 21.74     | "What we hope to do today ... we are interested in"                           | (rien — on laisse la phrase se dérouler avant d'introduire le mot-clé "analytic")
56.77     | 57.71   | 21.74       | 22.68     | "analytic terms"                                                               | Write Text("analytic") (colonne gauche)
57.71     | 60.05   | 22.68       | 25.02     | "that more often than not,"                                                    | (rien)
60.05     | 61.29   | 25.02       | 26.26     | "we prefer to visualize"                                                       | GrowArrow + Write Text("visualize") (colonne droite)
61.29     | 64.49   | 26.26       | 29.46     | "things more intuitively in terms of"                                          | (rien)
64.49     | 67.17   | 29.46       | 32.14     | "a graph or other suitable visual aid."                                        | Create petit graphe (axes + courbe montante) à côté de "visualize"
67.17     | 73.77   | 32.14       | 38.74     | "And that actually this is not quite as alien or as profound as it may seem."  | Indicate(groupe analytic/visualize) — légère mise en valeur, sans nouveau contenu
73.77     | 74.79   | 38.74       | 39.76     | (silence avant "Consider, for example, the businessman who says, profits rose.")| wait -> fin de la scène, juste avant la séquence 2

Aucun contenu au-delà de ces mots n'est ajouté : pas de tableau noir reconstitué
(la séquence 1 est purement orale dans le transcript, cf. lecture1_analysis.md §7 —
pas de tableau associé à cette séquence), pas de formule inventée.
"""

# Révision charte : les temps de cue() ci-dessous font foi (secondes depuis le début de la séquence).

import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "assets"))
from manim import *
from charte import *


class Lecture1Seg01(Scene):
    def until(self, t):
        """Attend jusqu'au temps local t (s), calé sur la table des repères."""
        dt = t - self.renderer.time
        if dt > 1 / 60:
            self.wait(dt)

    def cue(self, start, end, *anims):
        self.until(start)
        self.play(*anims, run_time=end - start)

    def construct(self):
        # 6.56 "Analytic Geometry instead"
        head = title("Analytic geometry")
        self.cue(6.56, 7.92, Write(head))

        # 8.48 "or A Picture Is Worth a Thousand Words."
        sub = body("A picture is worth a thousand words", MUTED, F_SECTION)
        sub.next_to(head, DOWN, buff=0.4)
        self.cue(8.48, 11.34, Write(sub))

        analytic = body("Analytic", OBJ1, F_TITLE)
        visualize = body("Visualize", OBJ2, F_TITLE)
        gap = Line(ORIGIN, RIGHT * 2.8)
        VGroup(analytic, gap, visualize).arrange(RIGHT, buff=0.1).move_to(DOWN * 0.2)
        arrow = link(gap.get_start(), gap.get_end())

        # 21.74 "analytic terms"
        self.cue(21.74, 22.68, Write(analytic))
        # 25.02 "we prefer to visualize"
        self.cue(25.02, 26.26, GrowArrow(arrow), Write(visualize))
        # 32.14 "this is not quite as alien or as profound..."
        self.cue(32.14, 33.14, Indicate(VGroup(analytic, arrow, visualize), scale_factor=1.05, color=None))
        self.until(39.30)
