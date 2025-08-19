# coding: utf-8

#appel des differentes librairies
#pandas : libraire pour analyser, nettoyer et manipuler les données
#matplotlib : pour visualiser les données et créer le fichier graphique
#pathlib : pour manipuler les chemins de fichiers et de dossiers
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path


#ROOT : dossier racine du projet
#DATA : chemin vers le fichier CSV contenant les données de l'iris
#VIZ : chemin vers le fichier de visualisation des données

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "iris.csv"
VIZ = ROOT / "viz" / "graphique_iris.png"


#Fonction principale : lit le fichier CSV, groupe les données par espece, calcule les statistiques, crée un graphique de dispersion et l'enregistre.
#Affiche les statistiques par espèce et enregistre le graphique dans un fichier PNG.

def main():
    # Lit le fichier CSV contenant les données de l'iris
    df = pd.read_csv(DATA)  
    grouped = df.groupby("species").agg(
        n=("sepal length (cm)", "count"),
        petal_length_mean=("petal length (cm)", "mean"),
        petal_width_mean=("petal width (cm)", "mean"),
        sepal_length_mean=("sepal length (cm)", "mean"),
        sepal_width_mean=("sepal width (cm)", "mean"),
    )
    print("Statistiques par espèce :")
    print(grouped)
    # Crée un graphique de dispersion des longueurs et largeurs des pétales
    plt.figure(figsize=(8, 6))
    for sp, sub in df.groupby("species"):
        plt.scatter(sub["petal length (cm)"], sub["petal width (cm)"], label=sp, alpha=0.7, s=36)

    plt.title("Iris : longueur vs largeur des pétales")
    plt.xlabel("Longueur du pétale (cm)")
    plt.ylabel("Largeur du pétale (cm)")
    plt.legend(title="Espèce")
    plt.grid(True, linestyle="--", linewidth=0.5, alpha=0.5)
    plt.tight_layout()
    plt.savefig(VIZ, dpi=160)
    print(f"Figure enregistrée : {VIZ}")


if __name__ == "__main__":
    main()
