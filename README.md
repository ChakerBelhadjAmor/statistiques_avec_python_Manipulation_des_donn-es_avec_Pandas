# Statistiques Descriptives avec Python

Travail pratique sur les statistiques descriptives avec Python et Pandas.

## Dataset

`Notes.xlsx` — contient les notes CC de la promotion ING2 pour 11 matières :

| Code | Matière |
|------|---------|
| SE   | Systèmes d'exploitation |
| ASE  | Atelier de systèmes d'exploitation |
| ALGA | Algorithmique avancée |
| PJ   | Programmation Java |
| TWA  | Technologies web avancées |
| RE   | Réseaux d'entreprises |
| ROO  | Recherche opérationnelle et optimisation |
| SGBD | Systèmes de gestion des bases de données |
| CE   | Comptabilité d'entreprise |
| TE   | Technical English |
| TRE  | Techniques de recherche d'emploi |

## Prérequis

```bash
pip install pandas matplotlib seaborn scipy openpyxl
```

## Utilisation

Placer `Notes.xlsx` dans le même dossier que `main.py`, puis exécuter :

```bash
python main.py
```

## Fichiers générés

Après exécution, les fichiers suivants sont créés dans le même dossier :

| Fichier | Description |
|---------|-------------|
| `resultats.txt` | Tous les résultats affichés en console |
| `boxplot_valeurs_aberrantes.png` | Boxplot pour la détection des valeurs aberrantes |
| `correlations_heatmap.png` | Carte thermique des corrélations entre matières |
| `distribution_SGBD.png` | Distribution des notes pour la matière choisie |
| `qqplot_SGBD.png` | Q-Q plot comparant à une loi normale |
| `comparaison_groupes.png` | Comparaison des moyennes entre tous les groupes |
| `groupe_GB_vs_promotion.png` | Comparaison du groupe GB avec la promotion entière |

## Exercices traités

1. **Effectif et matières** — nombre d'étudiants et de matières évaluées
2. **Statistiques descriptives** — moyenne, écart-type, min, max, détection des aberrantes (IQR)
3. **Corrélations** — matrice de corrélation, heatmap, identification des fortes corrélations
4. **Analyse des distributions** — histogramme, Q-Q plot, test de normalité de Shapiro-Wilk
5. **Analyse par groupe** — isolation du groupe GB et comparaison avec la promotion entière
