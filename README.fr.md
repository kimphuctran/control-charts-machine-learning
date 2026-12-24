# Control Charts and Machine Learning for Anomaly Detection in Manufacturing

[English](README.md) · **Français** · [Nederlands](README.nl.md) · [Tiếng Việt](README.vi.md)

Sous la direction de · Kim Phuc Tran  
Springer · 2022 · Springer Series in Reliability Engineering

[Fiche de l’ouvrage chez Springer](https://link.springer.com/book/10.1007/978-3-030-83819-5) · [Lancer l’expérience](https://kimphuctran.github.io/control-charts-machine-learning/?lang=fr) · [Modèle Python](lab.py) · [Exercices](EXERCISES.md) · [BibTeX](book.bib)

## Quelle carte détecte le plus vite un petit décalage ?

Une mesure de production se décale vers le haut. Suivez une carte de Shewhart unilatérale et une carte des sommes cumulées sur des séries simulées appariées. Chaque essai s’arrête au plus tard à la 2 000ᵉ observation.

[![Aperçu de l’expérience avec les réglages initiaux](preview.webp)](https://kimphuctran.github.io/control-charts-machine-learning/?lang=fr)

Pour un décalage de 0,75 écart type, le nombre moyen estimé d’observations avant alerte, plafonné à 2 000 par essai, est de 48,66 pour Shewhart et de 13,47 pour CUSUM.

Prenez comme référence la situation sans décalage. Comparez les moyennes du procédé sous contrôle avec leurs erreurs types de Monte-Carlo avant d’interpréter une variation du délai de détection.

## Reproduire l’exemple

[Téléchargez l’atelier](https://github.com/kimphuctran/control-charts-machine-learning/archive/refs/heads/master.zip), décompressez l’archive et ouvrez un terminal dans le dossier contenant `lab.py`. Utilisez Python 3.10 ou une version ultérieure. Le modèle repose uniquement sur la bibliothèque standard.

```sh
python lab.py
python lab.py --csv results.csv
python -m unittest -v
python lab.py --help
```

Pour travailler hors ligne, ouvrez `index.html`. Choisissez **Fixer la référence**, déplacez un curseur et comparez les nouvelles barres aux traits noirs. Le volet **Reproduire cette configuration en Python** indique la commande correspondant aux valeurs choisies. Le fichier CSV conserve les résultats sans arrondi.

Pour recalculer toutes les configurations et reconstruire `index.html`, lancez `python tools/build.py` à la racine du dépôt. Le script lit les [données bibliographiques](book.json) et exécute `lab.py` pour chaque configuration.

## Notice bibliographique

ISBN imprimé 978-3-030-83818-8 · ISBN numérique 978-3-030-83819-5 · [DOI 10.1007/978-3-030-83819-5](https://doi.org/10.1007/978-3-030-83819-5)

Les noms indiqués sont ceux des responsables de l’ouvrage. Cet exemple pédagogique indépendant utilise des données simulées. Il ne reproduit ni le texte du livre ni les résultats de ses chapitres.

[Tous les ateliers](https://kimphuctran.github.io/book-labs/?lang=fr) · [Livres et actes de conférences](https://sites.google.com/view/kim-phuc-tran#h.xxx9knt3r6xg)
