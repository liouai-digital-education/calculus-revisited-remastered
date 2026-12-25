# Analyse pédagogique — Lecture 1.010 "Analytic Geometry"

## 1. Métadonnées

- **Source** : MIT OCW, *MITRES18_006F10*, séquence 26_0101, "1.010 Analytic Geometry"
- **Durée** : 37 min (indiquée sur le tableau n°1)
- **Fichiers utilisés** : `lecture1_video.mp4`, `lecture1_transcript.pdf` (extrait via `pdftotext -upw ""`, protection par mot de passe vide), `lecture1_photos.pdf` (6 tableaux rasterisés, 2 pages)
- **Professeur** : non nommé dans le transcript ("PROFESSOR:")

## 2. Séquence pédagogique

1. **Accroche / recadrage du titre** — *motivation*. Le prof annonce que le cours "aurait dû s'appeler Functions" mais s'intitule "Analytic Geometry, ou une image vaut mille mots". Thèse annoncée : en calcul différentiel on raisonne analytiquement, mais on préfère visualiser géométriquement. (Transcript §7)

2. **Exemple d'accroche — "profits rose"** — *motivation par l'usage courant*. Identification langage courant ↔ vocabulaire mathématique : "increasing" (analytique) = "rising" (géométrique). (§9–11 ; Tableau 1, colonne gauche : graphe *P* vs *time*, courbe montante)

3. **Exemple 5/3 vs 6/3** — *motivation historique*. Division de tallies (bâtons) vs division d'un segment de longueur 5 ou 6 en 3 parties égales ; identification nombre ↔ point sur une droite (droite numérique). (§13–17 ; Tableau 1 : `5÷3, 6÷3`, segment gradué avec `5/3` marqué)

4. **Généralisation à la géométrie de Descartes** — *définition*. Passage du nombre-point (1D) au couple ordonné-point (2D). Insistance sur l'ordre : (2,3) ≠ (3,2). (§18–19 ; Tableau 1 : "POINTS AND ORDERED PAIRS", points (2,3) et (3,2) tracés)

5. **Dictionnaire analytique/géométrique** — *récapitulatif court*. "greater than" → "higher than" / "to the right of" ; "increasing" → "rising". (§20 ; Tableau 1, colonne droite)

6. **Retour à la fonction s = 16t²** — *exemple travaillé, machine à entrée/sortie*. La "distance machine" prend *t* en entrée et rend `16t²`. (§21–24 ; Tableau 2, en haut à gauche : `s = 16t²`, diagramme `t → [16t² machine] → distance/output`)

7. **Généralisation : entrée = couple ordonné** — *généralisation*. Volume d'un cylindre `V = πr²h` comme "volume machine" prenant l'entrée `(r,h)`. Calcul explicite : `(2,3) → 12π`, `(3,2) → 18π` (démontre que l'ordre du couple compte, écho de l'étape 4). (§25–27 ; Tableau 2 : `V = πr²h`, `(r,h) → [V-machine] → πr²h`, `(2,3)→12π`, `(3,2)→18π`)

8. **Limite de la visualisation : dimensions** — *aparté / mise en garde*. Une entrée à 2 mesures indépendantes exige déjà 3 dimensions pour tracer le graphe (2 pour l'entrée + 1 pour la sortie) ; à 3 mesures indépendantes, plus moyen de dessiner. Sous-titre proposé : "a picture is worth a thousand words *provided you could draw it*". (§27–28, pas de nouveau tableau — argument purement oral)

9. **Analogie algébrique : carré de (a+b)** — *exemple travaillé avec preuve géométrique*. `(a+b)² = a² + 2ab + b²`, justifié par un carré subdivisé en 4 aires (`a²`, deux `ab`, `b²`). (§29–32 ; Tableau 2, en haut à droite : `(a+b)²`, `a²+2abr+b²` [coquille OCR pour "2ab+"], grille 2×2 avec cases `a²`, `ab`, `ab`, `b²`)

10. **Extension au cube** — *généralisation avec preuve géométrique*. `(a+b)³ = a³ + 3a²b + 3ab² + b³`, justifiable par un cube subdivisé en 8 volumes (1×`a³`, 3×`a²b`, 3×`ab²`, 1×`b³`). (§33 ; Tableau 2 : `(a+b)³`, `a³+3a²b+3ab²+b³`)

11. **Contre-exemple critique : puissance 4** — *contre-exemple, point pédagogique central*. `(a+b)⁴ = a⁴ + 4a³b + 6a²b² + 4ab³ + b⁴` obtenu par le binôme de Newton, **sans** support géométrique possible (4 dimensions). Message : l'algèbre reste valide même quand l'image manque. (§34–35 ; Tableau 2 : `(a+b)⁴`, développement complet à 5 termes)

12. **Aparté linguistique** — *observation méta*. Pourquoi dit-on "a plus b cubed"/"squared" mais pas "a plus b to the fourth" avec un nom géométrique ? → l'influence du vocabulaire géométrique sur le langage algébrique standard. (§36, oral uniquement)

13. **Théorie des ensembles + cercle** — *définition/exemple travaillé*. `S = {(x,y) : x²+y² = 25}`. Test d'appartenance : `(3,4) ∈ S` (3²+4²=25), `(1,2) ∉ S` (1²+4=5≠25). Interprétation géométrique : `S` est le cercle de rayon 5 (justifié par Pythagore). (§40–43 ; Tableau 3, haut-gauche : `S = {(x,y): x²+y²=25}`, `(3,4)∈S`, `(1,2)∉S`, cercle avec rayon marqué)

14. **Inégalités ↔ intérieur/extérieur du cercle** — *généralisation*. `(1,2)` étant à distance <5 de l'origine, il est "à l'intérieur" du cercle ⇔ `x²+y² < 25` ; extérieur ⇔ `>25` ; sur le cercle ⇔ `=25`. (§44–48 ; même tableau, annotation "inside the circle")

15. **Transition vers les droites** — *transition/motivation*. Pourquoi commencer par les droites ? Parce qu'elles servent d'approximation locale à toute courbe (tangente au point *p*) — anticipation implicite du concept de dérivée. (§49–50 ; Tableau 3, haut-droite : "Why Straight lines?", courbe avec point *p*, tangente, angle *θ*)

16. **Interpolation logarithmique** — *exemple travaillé, mise en garde sur l'approximation linéaire*. `log 2 = 0.301`, `log 4 = 0.602`, interpolation linéaire donne `0.452` (moyenne), valeur réelle `log 3 = 0.477`. Explication géométrique de l'erreur : la sécante passe sous la courbe (courbe concave). (§51–56 ; Tableau 3 : "Interpolation", `log2=0.301`, `log4=0.602`, `0.477`)

17. **Définition analytique de la pente (slope)** — *définition*. `slope = rise/run = Δy/Δx = (y₂−y₁)/(x₂−x₁)`, indépendance de l'ordre des points (double changement de signe) et indépendance du choix des deux points (triangles semblables). (§57–64 ; Tableau 5, bas-gauche : "slope:", deux triangles semblables)

18. **Pente comme tangente trigonométrique** — *reformulation, avec mise en garde*. `m = tan φ`, valable seulement si échelles x/y identiques (sinon ambiguïté). (§65–66 ; Tableau 5 : `m = tan φ`)

19. **Angle entre deux droites, parallélisme, perpendicularité** — *dérivation*. Formule `tan(φ₁−φ₂) = (m₁−m₂)/(1+m₁m₂)`. Cas limites : droites parallèles ⇔ `m₁ = m₂` (numérateur nul) ; droites perpendiculaires ⇔ `m₁m₂ = −1` (dénominateur nul, tangente infinie). (§67–72 ; Tableau 5, droite : `m₁=tan φ₁`, `m₂=tan φ₂`, boîte finale `l₁⊥l₂ ⟺ m₁m₂=−1`)

20. **Équation d'une droite — cas parallèle à l'axe des y** — *définition*. Droite `x = a` définie comme `{(x,y) : x = a}`, avec insistance sur le langage ensembliste pour éviter la confusion avec un simple point. (§76–78 ; Tableau 4, haut-droite : "line ∥ to y-axis", `{(x,y): x=a} → x=a`)

21. **Équation d'une droite — cas général** — *définition*. Point + pente : `m = (y−y₁)/(x−x₁)`. (§79 ; Tableau 4, formule encadrée)

22. **Exemple travaillé complet** — *exemple travaillé*. Droite de pente 3 passant par `(2,5)` : `(y−5)/(x−2) = 3` → `y = 3x−1`. Vérification `(8,23) ∈ l` (23 = 3·8−1 ✓) vs `(8,12) ∉ l`, interprété géométriquement comme "sous la droite". (§80–86 ; Tableau 4, droite : "Example:", `m=3`, `(2,5)∈l`, `y−5=3(x−2)` → `y=3x−1` encadré)

23. **Équations simultanées ↔ intersection de droites** — *synthèse finale, dérivation*. Système `y = 3x−1`, `y = x+1` résolu algébriquement (`x=1`, `y=2`, point `(1,2)`) puis réinterprété géométriquement comme intersection `l₁ ∩ l₂`. Généralisation aux inégalités simultanées comme régions du plan (`y < x+1` ET `y > 3x−1`). Discussion des 3 cas (sécantes / parallèles distinctes / confondues) ↔ (solution unique / aucune solution / infinité de solutions). (§87–93 ; Tableau 6, bas-droite : "Simultaneous Equations", système, tracé de `l₁`, `l₂`, zone hachurée)

24. **Clôture** — *récapitulatif*. Retour à la thèse d'ouverture : l'objectif était de montrer comment identifier résultats analytiques et images géométriques. Renvoi au manuel pour les détails. (§94)

## 3. Objets mathématiques manipulés

| Objet | Forme symbolique (tableau) | Tableau | Rôle / transformation |
|---|---|---|---|
| Division comme point sur droite | `5÷3`, `6÷3`, segment gradué `5/3` | 1 | Identification nombre ↔ point |
| Couple ordonné, points du plan | `(2,3)`, `(3,2)` | 1 | Montre que l'ordre change le point |
| Dictionnaire analytique/géométrique | "greater than / higher than / to the right of", "increasing / rising" | 1 | Vocabulaire, pas de calcul |
| Fonction distance | `s = 16t²`, machine `t → [16t²] → distance` | 2 | Reprise du cours précédent, illustration "machine" |
| Volume du cylindre | `V = πr²h`, machine `(r,h) → [πr²h] → V`, `(2,3)→12π`, `(3,2)→18π` | 2 | Entrée à 2 dimensions, calcul numérique |
| Identité `(a+b)²` | `(a+b)² = a²+2ab+b²`, grille 2×2 (`a²`,`ab`,`ab`,`b²`) | 2 | Preuve géométrique par aire |
| Identité `(a+b)³` | `(a+b)³ = a³+3a²b+3ab²+b³` | 2 | Généralisation en volume |
| Identité `(a+b)⁴` | `(a+b)⁴ = a⁴+4a³b+6a²b²+4ab³+b⁴` | 2 | Contre-exemple : pas de preuve géométrique possible (4D) |
| Ensemble/cercle | `S = {(x,y): x²+y²=25}`, `(3,4)∈S`, `(1,2)∉S` | 3 | Test d'appartenance ↔ interprétation géométrique (cercle rayon 5) |
| Courbe + tangente | courbe quelconque, point *p*, tangente en *p*, angle *θ* | 3 | Motivation : droite = approximation locale |
| Table de logarithmes | `log2=0.301`, `log4=0.602`, interpolation `0.452` vs vraie valeur `0.477` | 3 | Illustre l'erreur de l'approximation linéaire |
| Pente d'une droite | `slope = rise/run = Δy/Δx = (y₂−y₁)/(x₂−x₁)` | 5 | Définition, indépendance du choix des points |
| Pente trigonométrique | `m = tan φ` | 5 | Reformulation, sous condition d'échelles égales |
| Angle entre deux droites | `tan(φ₁−φ₂) = (m₁−m₂)/(1+m₁m₂)` | 5 | Dérivé via formule trig. de différence d'angles |
| Condition de parallélisme | `m₁ = m₂` | 5 | Cas limite (numérateur nul) |
| Condition de perpendicularité | `l₁⊥l₂ ⟺ m₁m₂=−1` | 5 | Cas limite (dénominateur nul) |
| Droite verticale | `{(x,y): x=a} → x=a` | 4 | Cas particulier, langage ensembliste |
| Équation point-pente | `m = (y−y₁)/(x−x₁)` | 4 | Définition générale de l'équation d'une droite |
| Exemple droite `y=3x−1` | `m=3`, `(2,5)∈l`, `y−5=3(x−2)` → `y=3x−1` | 4 | Exemple travaillé complet + test d'appartenance |
| Système d'équations linéaires | `y=3x−1`, `y=x+1` → `x=1`, `(1,2)` | 6 | Résolution algébrique ↔ intersection géométrique `l₁∩l₂` |
| Système d'inégalités | `y<x+1`, `y>3x−1` | 6 | Région du plan bornée par les deux droites |

## 4. Concepts expliqués

- **Identification analytique/géométrique (thèse centrale)** — Toute notion analytique (accroissement, comparaison, appartenance) admet une traduction géométrique (montée, position relative, intérieur/extérieur) qui aide l'intuition sans remplacer la rigueur analytique. *Ancrage* : §7, §20, §48, répété à chaque étape du cours.

- **Droite numérique (number line)** — Un nombre unique se représente comme un point sur une droite ; ceci fonde tout le passage ultérieur au plan. *Ancrage* : §17, Tableau 1.

- **Géométrie de coordonnées (Descartes)** — Un couple ordonné se représente comme un point du plan ; "ordonné" est essentiel car `(2,3) ≠ (3,2)`. *Ancrage* : §18–19, Tableau 1.

- **Machine (fonction comme boîte entrée→sortie)** — Concept réutilisé du cours précédent, étendu ici à une entrée multidimensionnelle (couple ordonné). *Ancrage* : §21–27, Tableau 2.

- **Limite dimensionnelle de la visualisation** — Le nombre de dimensions nécessaires pour tracer un graphe est (dimension de l'entrée) + (dimension de la sortie) ; au-delà de 2 dimensions totales, on ne peut plus dessiner, mais l'algèbre reste opérante. C'est la mise en garde structurante du cours (le "picture is worth a thousand words *provided you could draw it*"). *Ancrage* : §28, §34–35 (contre-exemple `(a+b)⁴`).

- **Preuve par découpage géométrique (identités remarquables)** — `(a+b)²` et `(a+b)³` se démontrent par décomposition d'aire/de volume ; c'est une preuve *illustrative*, pas une preuve *nécessaire* (l'algèbre marche même sans image, comme le montre `(a+b)⁴`). *Ancrage* : §29–36, Tableau 2.

- **Ensemble solution ↔ lieu géométrique** — Une équation en `(x,y)` définit un ensemble de points ; ce lieu peut être une droite, un cercle, etc. Le test d'appartenance est purement algébrique, l'interprétation (cercle, intérieur, extérieur) vient *en plus*. *Ancrage* : §40–48, Tableau 3.

- **Approximation locale par la tangente** — Une droite tangente approxime une courbe au voisinage d'un point ; c'est la justification pédagogique de pourquoi on étudie les droites avant les courbes générales (prépare implicitement la dérivée). *Ancrage* : §49–50, Tableau 3.

- **Interpolation linéaire et son erreur** — Interpoler revient à remplacer une courbe par une sécante ; l'erreur dépend de la concavité de la courbe (ici log, la sécante est sous la courbe donc l'interpolation sous-estime). *Ancrage* : §51–56, Tableau 3.

- **Pente (slope) — définition objective d'une notion subjective ("slanty")** — Passage d'un jugement qualitatif ("très penché") à une mesure quantitative invariante : indépendante de l'étiquetage des points (double changement de signe) et du choix des deux points (triangles semblables). *Ancrage* : §57–64, Tableau 5.

- **Pente et angle — condition d'échelle** — `m = tan φ` n'est valide que si les échelles des deux axes sont identiques ; sinon on privilégie `Δy/Δx`, invariant par changement d'échelle. *Ancrage* : §65–66, Tableau 5.

- **Parallélisme et perpendicularité via les pentes** — Dérivés comme cas limites de la formule de l'angle entre deux droites (numérateur nul / dénominateur nul), pas posés comme définitions arbitraires. *Ancrage* : §71–72, Tableau 5.

- **Rôle du langage ensembliste dans la définition d'une droite** — Écrire `{(x,y): x=a}` plutôt que "le point x=a" évite l'ambiguïté dimension-1/dimension-2 ; le prof insiste explicitement sur ce point comme justification pédagogique de l'usage des ensembles. *Ancrage* : §76–78, Tableau 4.

- **Équations et inégalités comme régions du plan** — Une droite partage le plan en deux demi-plans (`<`/`>`) ; un système d'inégalités correspond à l'intersection de demi-plans. *Ancrage* : §86, §92–93, Tableau 6.

- **Systèmes d'équations linéaires ↔ intersection de droites** — Résolution algébrique et interprétation géométrique (point d'intersection) sont deux visages du même problème ; les trois cas de figure (unique/aucune/infinité de solutions) correspondent exactement à (sécantes/parallèles distinctes/confondues). *Ancrage* : §87–93, Tableau 6.

## 5. Notes de validation croisée

- **Coquille sur le Tableau 2** : le texte OCR du tableau donne `a²+2abr+b²` (un "r" parasite) au lieu de `a²+2ab+b²` ; le transcript audio (§29) confirme sans ambiguïté "a squared plus 2ab plus b squared" — écart attribuable à l'écriture manuscrite/OCR, pas à une erreur du professeur.
- **`m = tan'g`** apparaissant dans l'OCR brut du Tableau 4 correspond très probablement à `m = tan φ`, cohérent avec le Tableau 5 et le transcript (§65). Interprété comme tel.
- **Tableau 1, texte partiellement illisible** : quelques fragments en bas de la première image (`+4ab63`, `92226`, `ab`) ne correspondent à aucune étape claire du transcript à cet endroit précis — probablement un chevauchement d'un tableau ultérieur mal cadré par la photo. Signalé plutôt que reconstruit.
- **Aucune divergence de fond** entre le contenu oral et le contenu écrit n'a été trouvée sur les points mathématiques centraux (toutes les formules citées oralement apparaissent bien, correctement, sur les tableaux correspondants).
- **Limite de méthode** : l'extraction s'appuie sur le transcript et les 6 tableaux capturés en photo ; la vidéo elle-même n'a pas été visionnée image par image (format non nativement lisible par les outils utilisés), donc le minutage précis de chaque segment est déduit des marqueurs de discours ("let's return to...", "by the way...") plutôt que d'un timecode vérifié.

## 6. Synthèse en un paragraphe

Ce premier cours pose la thèse organisatrice de tout le module de géométrie analytique : les notions purement analytiques (accroissement, appartenance à un ensemble, résolution de système) sont toujours autosuffisantes, mais leur traduction géométrique (courbe montante, cercle, intersection de droites) apporte une intuition précieuse — à la seule condition que cette image reste *dessinable*, ce que le contre-exemple de `(a+b)⁴` (4 dimensions, aucune image possible) démontre in extremis ; le cours choisit ensuite la droite comme brique de base de toute la géométrie analytique à venir parce qu'elle approxime localement n'importe quelle courbe (tangente) et parce que sa pente admet une définition à la fois géométriquement motivée (triangles semblables, tangente trigonométrique) et algébriquement invariante, ce qui permet de faire découler, comme cas limites d'une seule formule, le parallélisme, la perpendicularité et enfin la résolution de systèmes d'équations/inégalités linéaires en termes de régions et d'intersections du plan.
