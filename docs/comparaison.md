# Comparaison des modèles et des normalisations — TP3

## 1. Protocole expérimental

Les quatre modèles sont évalués avec trois méthodes de normalisation :
StandardScaler, RobustScaler et MinMaxScaler.

La recherche des hyperparamètres est réalisée avec GridSearchCV
et une validation croisée stratifiée à trois plis, uniquement sur
les données d'entraînement.

La métrique utilisée est l'Average Precision (PR AUC dans le sujet).

Le pipeline comporte 20 variables explicatives avant transformation
et 47 variables après transformation, en raison de l'ajout de la
feature `a_un_credit` lors du TP2.

## 2. Résultats expérimentaux

| Modèle | StandardScaler | RobustScaler | MinMaxScaler |
|---|---:|---:|---:|
| Logistic Regression | 0.390 | 0.390 | 0.390 |
| HistGradientBoosting | **0.428** | **0.428** | **0.428** |
| Random Forest | 0.417 | 0.417 | 0.418 |
| KNN | 0.332 | 0.317 | 0.345 |

HistGradientBoosting obtient la meilleure performance en validation
croisée, avec une PR AUC de **0.428** pour les trois normalisations.

## 3. Meilleurs hyperparamètres

Les meilleurs hyperparamètres obtenus sont identiques pour les trois
normalisations.

| Modèle | Meilleurs hyperparamètres |
|---|---|
| Logistic Regression | `C = 1.0` |
| HistGradientBoosting | `learning_rate = 0.05`, `max_depth = None` |
| Random Forest | `max_depth = None`, `min_samples_leaf = 5` |
| KNN | `n_neighbors = 100` |

## 4. Analyse des résultats

### Question 1 — Quel modèle est insensible à la normalisation ?
### Lequel varie le plus ? Pourquoi ?

HistGradientBoosting obtient le même score affiché, 0.428, quelle
que soit la normalisation. Random Forest est également très peu
sensible à la normalisation, avec des scores compris entre 0.417
et 0.418.

Ces modèles reposent sur des arbres de décision qui utilisent des
seuils de séparation des variables plutôt que des distances entre
les observations.

La régression logistique utilise une combinaison pondérée des
variables. Son optimisation et sa régularisation peuvent être
influencées par leur échelle, même si les meilleurs scores obtenus
ici sont identiques à trois décimales.

KNN est le modèle le plus sensible à la normalisation :

- StandardScaler : 0.332
- RobustScaler : 0.317
- MinMaxScaler : 0.345
- Écart maximal : 0.028

Cette sensibilité s'explique par son fonctionnement fondé sur
les distances entre les observations.

### Question 2 — Pourquoi KNN est-il moins performant avec RobustScaler ?

La variable `pdays` contient de nombreuses valeurs égales à -1,
correspondant aux clients qui n'ont pas été contactés lors d'une
campagne précédente.

Lorsque le premier et le troisième quartile sont identiques,
l'écart interquartile est nul. RobustScaler utilise alors un
facteur d'échelle de remplacement égal à 1.

Les grandes valeurs positives de `pdays` peuvent ainsi conserver
une amplitude importante après transformation et dominer le
calcul des distances.

Cette situation peut expliquer la moins bonne performance de
KNN avec RobustScaler.

### Question 3 — Que faire lorsque le meilleur k se trouve au bord
### de la grille ?

Le meilleur nombre de voisins est `k = 100`, qui correspond à
la valeur maximale de la grille testée.

Il serait pertinent d'élargir la grille en testant, par exemple,
les valeurs suivantes :

- k = 100
- k = 150
- k = 200
- k = 300

Cela permettrait de vérifier si les performances continuent
à progresser.

Cette recherche supplémentaire devrait également être réalisée
uniquement sur les données d'entraînement.

### Question 4 — Pourquoi rechercher les hyperparamètres uniquement
### sur le train ?

La recherche des hyperparamètres doit être réalisée uniquement
sur les données d'entraînement pour éviter toute fuite
d'information (*data leakage*).

Les trois ensembles ont des rôles distincts :

- **Train (60 %)** : apprentissage et optimisation des hyperparamètres.
- **Validation (20 %)** : choix du modèle et du seuil de décision.
- **Test (20 %)** : évaluation finale des performances.

Utiliser les ensembles de validation ou de test pendant la
recherche des hyperparamètres pourrait produire une estimation
excessivement optimiste des performances du modèle.

## 5. Remarques expérimentales

Les résultats sont proches des valeurs de référence du sujet.
Les différences observées peuvent notamment être liées à l'ajout
de la variable `a_un_credit` et aux versions des bibliothèques
utilisées.

Un avertissement de convergence (`ConvergenceWarning`) a été
observé pour la régression logistique avec RobustScaler.
L'optimisation a atteint la limite de 1000 itérations.

Les résultats ont néanmoins été obtenus et le protocole initial
du sujet a été conservé.

## 6. Reproductibilité

Les expérimentations ont été réalisées avec :

- Python 3.11.16
- Scikit-learn 1.9.1
- MLflow 3.18.1
- Seed : 42
- Validation croisée : 3 plis stratifiés

Commande permettant de reproduire les 12 recherches :

    for s in standard robust minmax; do
        for m in logreg hgb rf knn; do
            uv run python -m mlops_projet.models.tuning --model $m --scaler $s
        done
    done