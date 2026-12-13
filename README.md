# CY-Antibio-Tech

Programme Python qui génère automatiquement des graphiques et des fichiers de données filtrés à partir des résultats d'une expérience de laboratoire : l'effet d'un cocktail d'antibiotiques, donné aux souris en début de vie, sur la quantité de bactéries vivantes du microbiote intestinal (groupe **antibiotique** comparé au groupe **placebo**).

Projet réalisé dans le cadre du cours de préING2 de CY Tech (2026-2027).

## Ce que fait le programme

Le programme lit le fichier CSV placé dans `input/`, puis crée :

| Fichier généré | Contenu |
|---|---|
| `output/fecal_data.csv` | Mesures fécales : identifiant de la souris, traitement, jour de l'expérience, quantité de bactéries |
| `output/cecal_data.csv` | Mesures cécales du jour de sacrifice : traitement, quantité de bactéries |
| `output/ileal_data.csv` | Mesures iléales du jour de sacrifice : traitement, quantité de bactéries |
| `images/fecal.png` | Zone entre les courbes min et max de chaque groupe, avec la courbe de moyenne |
| `images/cecal.png` | Boîtes à moustaches des deux groupes, avec tous les échantillons affichés |
| `images/ileal.png` | Même graphique pour l'iléon |

Sur tous les graphiques, les couleurs sont les mêmes : **rouge** pour le groupe antibiotique et **bleu** pour le groupe placebo. Chaque graphique a un titre, une légende et des axes avec leurs unités.

## Prérequis

- Python 3
- Les bibliothèques `pandas`, `numpy` et `matplotlib` :

```
pip install pandas numpy matplotlib
```

Le projet a été développé avec Spyder 6.

## Structure du projet

```
CY-Antibio-Tech/
├── main.py       script Python (à la racine)
├── README.md
├── input/        fichier CSV du laboratoire
├── images/       graphiques générés
└── output/       fichiers de données filtrées générés
```

## Utilisation

1. Placer **un seul** fichier CSV dans le dossier `input/`. Si plusieurs fichiers CSV s'y trouvent, le programme utilise le premier par ordre alphabétique.
2. Lancer le programme :
   - dans Spyder : ouvrir `main.py` et appuyer sur **F5** ;
   - ou dans un terminal, depuis la racine du projet : `python main.py`.
3. Récupérer les résultats dans `output/` et `images/`. Les graphiques s'affichent aussi à l'écran pendant l'exécution.

Le programme n'a aucune saisie à faire : il choisit tout seul le fichier à lire. Il crée les dossiers `images/` et `output/` s'ils n'existent pas.

## Format du fichier CSV attendu

- Séparateur de colonnes : point-virgule (`;`), décimales avec un point.
- Colonnes utilisées : `mouse_ID`, `treatment`, `experimental_day`, `sample_site`, `counts_live_bacteria_per_wet_g`.
- `treatment` vaut `Antibiotic` ou `Placebo`.
- `sample_site` vaut `Colon` (mesures fécales), `Caecum` ou `Ileum` (la casse n'a pas d'importance).

Le nombre de souris et le nombre de jours d'expérience ne sont pas fixés : le programme s'adapte aux données.

## Choix de traitement des données

- **Graphique fécal** : on garde les mesures du site `Colon`. Pour chaque groupe et chaque jour, la zone colorée va du minimum au maximum des souris du groupe, et la courbe en pointillés est la moyenne.
- **Graphiques cécal et iléal** : on garde le jour de sacrifice (`experimental_day = 0`, soit le 21e jour de vie). L'identifiant de la souris n'est pas conservé.
- Les graphiques tracent le **log10** de la quantité de bactéries, comme l'indique l'axe des ordonnées. Les fichiers CSV générés contiennent les valeurs brutes filtrées, sans transformation.

## Limitations fonctionnelles

- Les noms des colonnes, le séparateur `;`, les noms des traitements et ceux des sites de prélèvement sont écrits en constantes dans `main.py`. Un fichier avec une autre structure ne sera pas lu correctement sans modifier ces constantes.
- Un seul fichier CSV est traité par exécution.
- Le jour de sacrifice est fixé à `experimental_day = 0` : si l'expérience change ce jour-là, il faut modifier la constante `SACRIFICE_DAY`.
- Les lignes dont la mesure est vide ou inférieure ou égale à zéro sont ignorées, car elles ne peuvent pas être tracées en log10.
- Si un groupe n'a aucune mesure pour un graphique, il n'est tout simplement pas tracé.
- La zone du graphique fécal représente le minimum et le maximum du groupe, pas un écart-type.
- Le programme a été testé avec le fichier `data_small.csv`.
- Le programme ne produit pas d'interprétation des résultats : il génère les graphiques et les fichiers de données.
