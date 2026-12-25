# Single Variable Calculus (Herbert Gross, MIT OCW) — vidéos Manim

Pour chaque leçon : animations Manim calées sur l'audio original, avec portrait et sous-titres.

## Structure

    lectures/lectureNN/
      source/    fournis par l'utilisateur : un .mp4, un PDF dont le nom contient "transcript",
                 les tableaux (PDF, PNG ou JPG)
      work/      audio.mp3, transcript.txt, boards/, subtitles.srt, timestamps.json,
                 analysis.md, segments.json
      scenes/    segMM.py   (classe LectureNNSegMM)
      renders/   segMM.mp4  (1920x1080, 60 fps)
      final/     lectureNN.mp4 et lectureNN.srt
    assets/      charte graphique ; portrait_gross.png (facultatif, non distribué)
    scripts/     prepare.py, assemble.py
    portfolio/   un PDF de storyboard par leçon
    study-materials/  documents d'étude autonome (LaTeX, anglais)
      *.tex      feuille de route, livret pré-test, compagnons et fiches par leçon,
                 notes chap. I–III, cahiers d'exercices unités 1–4
      styles/charte.sty   style commun (couleurs de la charte Manim, encadrés)
      pdf/       PDF compilés (versionnés) ; build/ = fichiers auxiliaires (ignorés)
      build.py   `python study-materials/build.py [nom ...]` : pdflatex ×2, rapport
                 pages / overfull / caractères manquants
    _archive/    intermédiaires et anciennes versions

NN et MM sont sur deux chiffres. La lecture01 est terminée et sert de référence de style
(ses classes s'appellent `Lecture1SegMM`).

## Chaîne de production d'une leçon

1. `py -3.13 scripts/prepare.py NN` (Python 3.13 : c'est lui qui a faster-whisper et manim).
2. Agent `lecture-concept-extractor` : écrit `work/analysis.md` en anglais.
3. Écrire `work/segments.json` : début de chaque séquence en secondes (tiré de `timestamps.json`)
   et `end`, fin de la parole du cours. Exclure le générique OCW d'ouverture et de fin.
   Faire valider le découpage par l'utilisateur avant d'animer.
4. Agent `manim-lecture-animator`, une séquence à la fois :
   `py -3.13 -m manim -qh --media_dir <scratchpad> lectures/lectureNN/scenes/segMM.py LectureNNSegMM`
   puis copier le rendu vers `renders/segMM.mp4`.
5. `python scripts/assemble.py NN`

## Règles

- Suivre la charte graphique `assets/charte_graphique.md` (module `assets/charte.py`) ; les résultats clés sont encadrés.

- Contenu parlé et notation fidèles aux sources ; signaler toute illustration absente des tableaux.
- Laisser libres le coin bas gauche (portrait, environ 200x250 px) et la bande basse d'environ
  90 px (sous-titres). Sinon, mettre `"subtitles": "right"` sur la séquence dans segments.json.
- Ne pas créer d'autres fichiers à la racine ; les essais vont dans le scratchpad.

## Documents d'étude (study-materials/)

- Rédaction en anglais britannique (neighbourhood, colour) ; glossaires avec colonne française.
- Sources : study guide du Block I et notes de Gross (Sets, Functions and Graphs) ; signaler
  tout ajout qui n'en vient pas (« not in the Notes », ponts remplaçant Thomas).
- Couleurs : bleu = f / analytique, vert = géométrique, orange = mise en valeur, rouge = erreur.
- Chaque document doit compiler avec 0 overfull et 0 caractère manquant ; vérifier le rendu.
- La leçon 1.025 du study guide (unité 4) est la leçon 03 ; la leçon 0.000 n'est pas couverte.
