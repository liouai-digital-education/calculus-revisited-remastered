"""Charte graphique commune (voir assets/charte_graphique.md).

Dans une scène :
    import sys; from pathlib import Path
    sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "assets"))
    from charte import *
"""
import importlib.util
from pathlib import Path
from types import SimpleNamespace

from manim import (Arrow, Axes, DashedLine, Dot, SurroundingRectangle, Tex, MathTex, UP)

# Couleurs
GOLD_T = "#FFD866"   # titre, cadre d'un résultat clé
INK = "#FFFFFF"      # texte, formules, courbe étudiée
MUTED = "#A8A8A8"    # axes, légendes, apartés
OBJ1 = "#5CC8F2"     # objet 1, analytique
OBJ2 = "#8BD17C"     # objet 2, géométrique, vrai
BUILD = "#FF9F45"    # construction, approximation
WRONG = "#FF6B6B"    # faux, exclusion

# Tailles
F_TITLE, F_SECTION, F_MAIN, F_BODY, F_LABEL = 48, 36, 44, 32, 26

# Traits
W_AXIS, W_CURVE, W_BUILD, W_FRAME = 2, 4, 2, 2
TIP = 0.18           # flèches fines aux extrémités des axes
DOT_R = 0.07


def title(text):
    return Tex(text, font_size=F_TITLE, color=GOLD_T).to_edge(UP, buff=0.4)


def body(text, color=INK, size=F_BODY):
    return Tex(text, font_size=size, color=color)


def formula(*parts, color=INK, size=F_BODY):
    return MathTex(*parts, font_size=size, color=color)


def boxed(mobject):
    """Cadre or d'un résultat clé."""
    return SurroundingRectangle(mobject, color=GOLD_T, stroke_width=W_FRAME, buff=0.18)


def axes(x_range, y_range, x_length, y_length, **kwargs):
    """Axes gradués, gris, flèches fines. Placer les points avec .c2p()."""
    config = {"color": MUTED, "stroke_width": W_AXIS, "include_ticks": True,
              "tip_width": TIP, "tip_height": TIP, "tick_size": 0.07}
    config.update(kwargs.pop("axis_config", {}))
    return Axes(x_range=x_range, y_range=y_range, x_length=x_length,
                y_length=y_length, axis_config=config, **kwargs)


def axis_names(ax, x="x", y="y"):
    """Noms des axes ; x et y acceptent du LaTeX (ex. r"\\text{Profits}")."""
    lx = formula(x, color=MUTED, size=F_LABEL).next_to(ax.x_axis.get_end(), buff=0.15)
    ly = formula(y, color=MUTED, size=F_LABEL).next_to(ax.y_axis.get_end(), UP, buff=0.15)
    return lx, ly


def point(position, color=OBJ1):
    return Dot(position, radius=DOT_R, color=color)


def guide(start, end, color=MUTED):
    return DashedLine(start, end, color=color, stroke_width=W_BUILD)


def link(start, end, color=INK):
    """Flèche fine (remplace '->' dans le texte ; en ligne : $\\to$, $\\leftrightarrow$)."""
    return Arrow(start, end, color=color, stroke_width=3, buff=0.2,
                 max_tip_length_to_length_ratio=0.12)


def final_state(scene_file, number):
    """Etat final exact de segNN.py : la scene est rejouee sans rendu ni attente.

    Dans la scene suivante :
        prev = final_state(__file__, 5)
        self.add(*prev.mobjects)
    La scene rejouee expose son titre dans `prev.head` et ses objets utiles dans `prev.keep`.
    """
    path = Path(scene_file).with_name(f"seg{number:02d}.py")
    spec = importlib.util.spec_from_file_location(path.stem, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    cls = next(v for k, v in vars(module).items() if k.endswith(f"Seg{number:02d}"))
    prev = cls()

    def instant(*anims, **kwargs):
        compiled = prev.compile_animations(*anims, **kwargs)
        prev.add_mobjects_from_animations(compiled)
        for a in compiled:
            a._setup_scene(prev)
            a.begin()
        for a in compiled:
            a.finish()
            a.clean_up_from_scene(prev)

    prev.play = instant
    prev.wait = prev.until = lambda *args, **kwargs: None
    prev.construct()
    return prev


def others(scene, *kept):
    """Objets de la scene hors `kept` (pour tout effacer sauf le titre, etc.), groupes mixtes compris."""
    family = {id(x) for k in kept for x in k.get_family()}

    def split(m):
        if id(m) in family:
            return []
        if not family & {id(x) for x in m.get_family()}:
            return [m]
        return [x for sub in m.submobjects for x in split(sub)]

    return [x for m in scene.mobjects for x in split(m)]
