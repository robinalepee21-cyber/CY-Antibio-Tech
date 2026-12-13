# CY-Antibio-Tech

## Présentation

CY-Antibio-Tech est un programme Python qui génère automatiquement des graphiques et des fichiers de données filtrées à partir des résultats d'une expérience de laboratoire. Dans cette expérience, des souris reçoivent un cocktail d'antibiotiques en début de vie, et on regarde l'impact de ce traitement sur la quantité de bactéries vivantes dans leur microbiote intestinal. Un groupe de souris est traité avec l'antibiotique et un autre groupe reçoit un placebo, ce qui permet de comparer les deux. Ce projet a été réalisé dans le cadre du cours de préING2 de CY Tech (2026-2027).

## Ce que fait le programme

Le programme lit le fichier CSV placé dans le dossier input, puis crée trois fichiers de données filtrées dans le dossier output et trois graphiques dans le dossier images. Le premier graphique concerne les bactéries présentes dans les matières fécales : il montre, pour chaque groupe, une zone colorée entre la courbe minimale et la courbe maximale des souris, avec une courbe de moyenne au milieu. Les deux autres graphiques concernent le caecum et l'iléon : ce sont des diagrammes en boîte qui comparent le groupe antibiotique et le groupe placebo, avec tous les échantillons affichés en plus de la boîte. Les fichiers générés s'appellent fecal_data.csv, cecal_data.csv et ileal_data.csv pour les données, et fecal.png, cecal.png et ileal.png pour les images. Chaque fichier de données correspond au graphique du même nom.

Sur les trois graphiques, les couleurs sont les mêmes : le rouge représente le groupe antibiotique et le bleu représente le groupe placebo. Chaque graphique possède un titre, une légende et des axes avec leurs unités.

## Installation et utilisation

Il faut avoir Python 3 et les bibliothèques pandas, numpy et matplotlib, que l'on peut installer avec la commande `pip install pandas numpy matplotlib`. Le projet a été développé avec Spyder 6.

Le script main.py se trouve à la racine du projet, à côté des dossiers input, images et output. Pour l'utiliser, il faut placer un seul fichier CSV dans le dossier input (si plusieurs fichiers CSV s'y trouvent, le programme prend le premier par ordre alphabétique), puis lancer le programme. Dans Spyder, on ouvre main.py et on appuie sur F5. Dans un terminal, on se place à la racine du projet et on tape `python main.py`. Le programme ne demande aucune saisie : il trouve tout seul le fichier à lire, crée les dossiers images et output s'ils n'existent pas, puis enregistre les résultats. Les graphiques s'affichent aussi à l'écran pendant l'exécution.

## Format du fichier CSV attendu

Le fichier doit utiliser le point-virgule comme séparateur de colonnes et le point comme séparateur décimal. Le programme utilise les colonnes mouse_ID, treatment, experimental_day, sample_site et counts_live_bacteria_per_wet_g. La colonne treatment contient Antibiotic ou Placebo, et la colonne sample_site contient Colon pour les mesures fécales, Caecum ou Ileum pour les autres, sans que la casse ait d'importance. Le nombre de souris et le nombre de jours d'expérience ne sont pas fixés : le programme s'adapte aux données qu'il reçoit.

## Choix de traitement des données

Pour le graphique fécal, on garde uniquement les mesures du site Colon. Pour chaque groupe et chaque jour d'expérience, la zone colorée va de la valeur minimale à la valeur maximale mesurée sur les souris du groupe, et la courbe en pointillés représente la moyenne. Pour les graphiques du caecum et de l'iléon, on garde uniquement le jour du sacrifice des souris, qui correspond au 21e jour de vie, soit experimental_day égal à 0 dans les données. L'identifiant de la souris n'est alors plus conservé, car le but est de comparer les valeurs de chaque groupe dans son ensemble.

Les graphiques tracent le logarithme en base 10 de la quantité de bactéries, comme l'indique l'axe des ordonnées. Les fichiers CSV générés contiennent en revanche les valeurs brutes filtrées, sans transformation.

## Limitations fonctionnelles

Les noms des colonnes, le séparateur point-virgule, les noms des traitements et ceux des sites de prélèvement sont écrits sous forme de constantes dans main.py. Un fichier qui aurait une autre structure ne serait donc pas lu correctement sans modifier ces constantes. Le programme ne traite qu'un seul fichier CSV par exécution. Le jour de sacrifice est fixé à experimental_day égal à 0, et il faudrait modifier la constante SACRIFICE_DAY si l'expérience changeait cette date.

Les lignes dont la mesure est vide ou inférieure ou égale à zéro sont ignorées, car elles ne peuvent pas être représentées sur une échelle logarithmique. Si un groupe n'a aucune mesure pour un graphique, il n'est tout simplement pas tracé. La zone du graphique fécal représente le minimum et le maximum du groupe et non un écart-type. Le programme a été testé avec le fichier data_small.csv. Enfin, il ne produit pas d'interprétation des résultats : il génère uniquement les graphiques et les fichiers de données.
