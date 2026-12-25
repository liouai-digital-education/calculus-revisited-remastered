# Charte graphique — Single Variable Calculus (proposition v1, à valider)

Valable pour toutes les leçons. Principe : **une couleur = un rôle**, **une zone = un contenu**.

## 1. Fond et couleurs

Fond noir `#000000` (celui des segments actuels).

| Rôle | Nom | Code | Usage |
|---|---|---|---|
| Titre / résultat à retenir | Or | `#FFD866` | titre du segment, cadre autour d'une formule clé |
| Texte et tracés neutres | Blanc | `#FFFFFF` | texte courant, formules, courbe étudiée |
| Secondaire | Gris | `#A8A8A8` | axes, graduations, légendes, apartés |
| Objet 1 | Bleu | `#5CC8F2` | première droite, premier point, notion **analytique** |
| Objet 2 | Vert | `#8BD17C` | second objet, notion **géométrique**, « vrai » ✓ |
| Construction | Orange | `#FF9F45` | approximation, sécante, tangente, mise en évidence temporaire |
| Erreur / exclusion | Rouge | `#FF6B6B` | « faux » ✗, ∉, mise en garde |

Règles :
- Un objet garde la même couleur dans sa formule, son dessin et ses étiquettes.
- Au plus 3 couleurs d'accent à l'écran, en plus du titre.
- Une information ne repose jamais sur la seule couleur (ajouter ✓, ✗, un mot ou un pointillé).

## 2. Typographie

Tout le texte en LaTeX (`Tex`, `MathTex`) : même famille que les formules, aucune police à installer.

| Niveau | Taille (`font_size`) |
|---|---|
| Titre | 48 |
| Sous-titre de section | 36 |
| Formule principale | 44 |
| Texte courant et formules secondaires | 32 |
| Étiquettes de figure et légendes | 26 (minimum absolu) |

Texte à l'écran en anglais, majuscule en début de phrase seulement. Pas de notes de travail à l'écran.

## 3. Mise en page (cadre 14,22 × 8 unités)

| Zone | Position | Contenu |
|---|---|---|
| Titre | haut centré, `to_edge(UP, buff=0.4)` | un seul titre par segment |
| Contenu | de y = 2,6 à y = −3,0 | figure et texte |
| Réservé portrait | x < −5,4 et y < −2,0 | rien |
| Réservé sous-titres | y < −3,0 | rien |

- Figure + texte : deux colonnes (figure à gauche, formules à droite), centrées en x = −3,2 et x = 3,2.
- Espace minimal entre deux éléments : 0,25 unité. Aucun chevauchement, même pendant une transition.
- Une étiquette ne traverse ni un axe ni une courbe.

## 4. Figures

| Élément | Épaisseur (`stroke_width`) | Style |
|---|---|---|
| Axes | 2 | gris, flèches petites, noms `x`, `y` en 26 |
| Courbes et droites étudiées | 4 | trait plein |
| Constructions, projections | 2 | pointillés |
| Cadres | 2 | or |

Points : `Dot(radius=0.07)`. Surfaces : remplissage à 25 % d'opacité. Les points sont placés avec les coordonnées des axes (`axes.c2p`), sans facteur correctif.

## 5. Animation

| Action | Animation | Durée |
|---|---|---|
| Apparition d'un texte ou d'une formule | `Write` | 0,8 à 1,5 s |
| Apparition d'un dessin | `Create` | 1 à 2 s |
| Légende | `FadeIn` | 0,5 s |
| Transformation d'une formule | `TransformMatchingTex` | 1 s |
| Mise en évidence | `Indicate` ou cadre or | 1 s |
| Disparition | `FadeOut` | 0,5 s |

- Chaque élément apparaît au moment où le professeur en parle.
- On efface ce qui n'est plus commenté avant d'ajouter du neuf.

## 6. Habillage (fait par `scripts/assemble.py`, inchangé)

Portrait en bas à gauche, sous-titres Arial 42 blancs sur bandeau, 1920×1080 à 60 images/s.
