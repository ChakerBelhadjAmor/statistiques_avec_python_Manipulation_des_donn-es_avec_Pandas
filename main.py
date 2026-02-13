import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats
import numpy as np
import os
import sys

file_path = "Notes.xlsx"
MON_GROUPE = "GB"
MATIERE_PREFEREE = "RE"
output_dir = os.getcwd()
log_file = open(os.path.join(output_dir, "resultats.txt"), "w", encoding="utf-8")
sys.stdout = log_file
df = pd.read_excel(file_path, sheet_name="Feuil2")
print("Apercu du dataset :")
print(df.head())
print("\nInformations sur le dataset :")
print(df.info())

numeric_cols = df.select_dtypes(include="number")


# question 1 (a)
nb_etudiants = df.shape[0]
print("\nNombre d'etudiants dans la promotion :", nb_etudiants)

# question 1 (b)
nb_matieres = numeric_cols.shape[1]
print("Nombre de matieres evaluees :", nb_matieres)


# question 2 (a)
print("\nMoyenne de la promotion par matiere :")
print(numeric_cols.mean().round(2))

# question 2 (b)
print("\nEcart-type par matiere :")
print(numeric_cols.std().round(2))
print("Un ecart-type eleve indique une forte dispersion des notes.")
print(
    "Un ecart-type faible indique que les notes sont regroupees autour de la moyenne."
)

# question 2 (c)
print("\nValeurs minimales et maximales par matiere :")
minmax = pd.DataFrame({"Min": numeric_cols.min(), "Max": numeric_cols.max()})
print(minmax)

# question 2 (d)
print("\nDetection des valeurs aberrantes (methode IQR) :")
aberrantes_trouvees = False
for col in numeric_cols.columns:
    Q1 = numeric_cols[col].quantile(0.25)
    Q3 = numeric_cols[col].quantile(0.75)
    IQR = Q3 - Q1
    borne_inf = Q1 - 1.5 * IQR
    borne_sup = Q3 + 1.5 * IQR
    outliers = df[(numeric_cols[col] < borne_inf) | (numeric_cols[col] > borne_sup)]
    if not outliers.empty:
        aberrantes_trouvees = True
        print(f"\nMatiere : {col}")
        print(f"Bornes IQR : [{borne_inf:.2f}, {borne_sup:.2f}]")
        print(outliers[[col]])

if not aberrantes_trouvees:
    print("Aucune valeur aberrante detectee.")

plt.figure(figsize=(12, 5))
sns.boxplot(data=numeric_cols)
plt.title("Boite a moustaches - Detection des valeurs aberrantes")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(os.path.join(output_dir, "boxplot_valeurs_aberrantes.png"), dpi=150)
plt.show()


# question 3 (a)
corr = numeric_cols.corr()
print("\nMatrice de correlation :")
print(corr.round(2))

plt.figure(figsize=(11, 7))
sns.heatmap(corr, annot=True, cmap="coolwarm", fmt=".2f", linewidths=0.5)
plt.title("Carte thermique des correlations entre matieres")
plt.tight_layout()
plt.savefig(os.path.join(output_dir, "correlations_heatmap.png"), dpi=150)
plt.show()

# question 3 (b)
print("\nFortes correlations detectees :")
SEUIL_POS = 0.6
SEUIL_NEG = -0.4
forte_corr = False
for i in range(len(corr.columns)):
    for j in range(i + 1, len(corr.columns)):
        val = corr.iloc[i, j]
        mat1 = corr.columns[i]
        mat2 = corr.columns[j]
        if val >= SEUIL_POS:
            print(f"Forte correlation POSITIVE : {mat1} <-> {mat2}  (r = {val:.2f})")
            forte_corr = True
        elif val <= SEUIL_NEG:
            print(f"Forte correlation NEGATIVE : {mat1} <-> {mat2}  (r = {val:.2f})")
            forte_corr = True
if not forte_corr:
    print("Aucune forte correlation detectee.")


# question 4 (a)
if MATIERE_PREFEREE in numeric_cols.columns:
    matiere = MATIERE_PREFEREE
else:
    matiere = numeric_cols.columns[0]
    print(f"Matiere '{MATIERE_PREFEREE}' non trouvee, utilisation de '{matiere}'.")

print(f"\nAnalyse de la matiere : {matiere}")
print(df[matiere].describe().round(2))

plt.figure(figsize=(8, 5))
sns.histplot(data=df, x=matiere, kde=True, bins=10, color="steelblue")
plt.title(f"Distribution des notes - {matiere}")
plt.xlabel("Notes")
plt.ylabel("Frequence")
plt.tight_layout()
plt.savefig(os.path.join(output_dir, f"distribution_{matiere}.png"), dpi=150)
plt.show()

# question 4 (b)
plt.figure(figsize=(6, 6))
stats.probplot(df[matiere].dropna(), plot=plt)
plt.title(f"Q-Q plot - {matiere}")
plt.tight_layout()
plt.savefig(os.path.join(output_dir, f"qqplot_{matiere}.png"), dpi=150)
plt.show()

stat, p_value = stats.shapiro(df[matiere].dropna())
print(f"\nTest de Shapiro-Wilk pour '{matiere}' :")
print(f"Statistique W = {stat:.4f}, p-value = {p_value:.4f}")
if p_value > 0.05:
    print("p > 0.05 : la distribution suit approximativement une loi normale.")
else:
    print("p <= 0.05 : la distribution ne suit pas une loi normale.")


# question 5 (a)
if "Gp" in df.columns:
    groupes = ["GA", "GB", "GC", "GD"]

    df_mon_groupe = df[df["Gp"] == MON_GROUPE]
    print(f"\nNotes des etudiants du groupe {MON_GROUPE} :")
    print(df_mon_groupe)

    # question 5 (b)
    moyennes_groupes = {}
    for g in groupes:
        df_g = df[df["Gp"] == g]
        moyennes_groupes[g] = df_g[numeric_cols.columns].mean()

    comparaison = pd.DataFrame(moyennes_groupes)
    comparaison["Promotion"] = numeric_cols.mean()
    print("\nTableau comparatif des moyennes par groupe :")
    print(comparaison.round(2))

    diff_GB = (comparaison[MON_GROUPE] - comparaison["Promotion"]).round(2)
    print(f"\nEcarts du groupe {MON_GROUPE} par rapport a la promotion :")
    for mat, ecart in diff_GB.items():
        signe = "+" if ecart >= 0 else ""
        print(f"  {mat:>6} : {signe}{ecart}")

    plt.figure(figsize=(14, 6))
    comparaison.T.plot(kind="bar", figsize=(14, 6))
    plt.title("Comparaison des moyennes par groupe et promotion")
    plt.ylabel("Moyenne des notes")
    plt.xlabel("Groupe")
    plt.xticks(rotation=0)
    plt.legend(title="Matieres", bbox_to_anchor=(1.05, 1), loc="upper left")
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, "comparaison_groupes.png"), dpi=150)
    plt.show()

    fig, ax = plt.subplots(figsize=(12, 5))
    x = np.arange(len(comparaison.index))
    width = 0.35
    ax.bar(
        x - width / 2,
        comparaison[MON_GROUPE],
        width,
        label=f"Groupe {MON_GROUPE}",
        color="royalblue",
    )
    ax.bar(
        x + width / 2,
        comparaison["Promotion"],
        width,
        label="Promotion entiere",
        color="coral",
    )
    ax.set_xticks(x)
    ax.set_xticklabels(comparaison.index, rotation=45)
    ax.set_ylabel("Moyenne")
    ax.set_title(f"Groupe {MON_GROUPE} vs Promotion - Moyenne par matiere")
    ax.legend()
    plt.tight_layout()
    plt.savefig(
        os.path.join(output_dir, f"groupe_{MON_GROUPE}_vs_promotion.png"), dpi=150
    )
    plt.show()

else:
    print("Colonne 'Gp' absente du dataset - analyse par groupe ignoree.")
