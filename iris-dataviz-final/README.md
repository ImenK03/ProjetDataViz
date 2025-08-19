# Projet DataViz — Iris (Source: Kaggle)

## Résumé
- En analysant le dataset Iris, on a découvert que l’espèce Virginica a les pétales les plus longs en moyenne (≈ 5,55 cm). Elle dépasse la deuxième espèce (Versicolor) d’environ 1,3 cm
- Le graphique `viz/graphique_iris.png` illustre la différence entre les trois espèces.

## 1) Source des données 
- **Source** : Kaggle Datasets  
  Lien : https://www.kaggle.com/datasets/uciml/iris
- **Remarque pratique** : Pour ce projet, le fichier `data/iris.csv` inclus reproduit le contenu du dataset Iris standard. Vous pouvez soit :
  1) utiliser directement `data/iris.csv` (fourni),  
  2) ou télécharger la version Kaggle et remplacer le CSV.
- **Taille** : 150 lignes, 3 espèces (`setosa`, `versicolor`, `virginica`), 4 variables (longueur/largeur sépales + pétales).

## 2) Démarche
### Préparation des données
- Chargement du jeu de données, renommage des espèces avec leurs vrais noms, sauvegarde en CSV: `data/iris.csv`.
### Question posée
- *Quelle espèce a les pétales les plus longs en moyenne ?*
### Analyse
- Calcul de la moyenne et de l’écart-type de la longueur des pétales par espèce.Résultats sauvegardés dans `data/iris_summary.csv` 
### Visualisation
- Création d’un nage de points (longueur vs largeur des pétales).
Chaque espèce a sa couleur `viz/graphique_iris.png`.
### Interprétation
- Les trois espèces sont bien séparées dans l’espace “longueur/largeur des pétales”. Virginica sort du lot : ce sont les fleurs aux pétales les plus longs.

## 3) Rejouer l'analyse
```bash
pip install -r requirements.txt
python scripts/analysis.py
```
Ce qui va recalculer les statistiques et générer le graphique

## 4) Organisation du projet
```
iris-dataviz-final/
├── data/
│   ├── iris.csv
│   └── iris_summary.csv
├── scripts/
│   └── analysis.py
├── viz/
│   └── graphique_iris.png
├── README.md
└── requirements.txt
