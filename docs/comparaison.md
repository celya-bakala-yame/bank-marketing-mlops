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
## 7. Suivi des expérimentations avec MLflow

Les quatre modèles ont été entraînés avec StandardScaler.
Chaque entraînement a été enregistré dans l'expérience
`bank-marketing` avec MLflow.

Pour chaque run, les informations suivantes sont conservées :

- Le modèle et la méthode de normalisation.
- Les meilleurs hyperparamètres.
- Le seuil de décision optimal.
- La graine aléatoire.
- La PR AUC en validation croisée.
- La PR AUC sur le test.
- Le coût métier sur la validation et le test.
- L'empreinte MD5 du fichier de données.
- L'état du dépôt Git.
- Le pipeline entraîné, sérialisé au format skops.

### Résultats sur l'ensemble de validation

| Modèle | Seuil optimal | PR AUC (CV) | Coût validation | Coût test |
|---|---:|---:|---:|---:|
| Logistic Regression | 0.10 | 0.390 | 32 185 EUR | 31 330 EUR |
| HistGradientBoosting | 0.10 | 0.428 | 28 395 EUR | 28 650 EUR |
| Random Forest | 0.15 | 0.417 | 29 560 EUR | 29 810 EUR |
| KNN | 0.10 | 0.332 | 32 620 EUR | 33 120 EUR |

## 8. Choix du meilleur modèle

### Question 1 — Quel modèle choisir et pourquoi ?

Le modèle retenu est HistGradientBoosting (HGB),
avec les hyperparamètres suivants :

- Normalisation : StandardScaler.
- learning_rate : 0.05.
- max_depth : None.
- Seuil de décision : 0.10.

Ce modèle minimise le coût métier sur l'ensemble
de validation, avec un coût de 28 395 euros.

Par rapport à la régression logistique, il permet
une économie de 3 790 euros, soit une réduction
du coût de 11.78 %.

Il présente également la meilleure PR AUC
en validation croisée, avec un score de 0.428.

### Question 2 — Pourquoi choisir sur cout_val et non cout_test ?

L'ensemble de validation est réservé au choix
du modèle et du seuil de décision.

L'ensemble de test doit rester indépendant de
ces décisions afin de fournir une estimation
des performances sur des données non utilisées
pour sélectionner le modèle.

Choisir le modèle en fonction de cout_test
introduirait un biais de sélection et pourrait
conduire à une estimation trop optimiste
des performances finales.

## 9. Reproduire les expérimentations MLflow

Depuis la racine du dépôt :

    for m in logreg hgb rf knn; do
        uv run python -m mlops_projet.models.train --model $m
    done

Pour consulter les résultats :

    uv run mlflow ui --backend-store-uri sqlite:///mlflow.db --port 5001

L'interface est accessible à l'adresse :

http://127.0.0.1:5001

---

# TP4 — Registre de modèles MLflow

## 1. Inscription des modèles au registre

Les quatre modèles ont été enregistrés dans le registre
MLflow sous le nom `bank-marketing`.

| Version | Modèle | Coût validation | Alias |
|---|---|---:|---|
| 1 | Logistic Regression | 32 185 EUR | - |
| 2 | HistGradientBoosting | 28 395 EUR | champion |
| 3 | KNN | 32 620 EUR | - |
| 4 | Random Forest | 29 560 EUR | challenger |

Les coûts de validation obtenus sont identiques à ceux
du TP3, ce qui confirme leur reproductibilité.

## 2. Sécurité et traçabilité

L'option `--register` refuse l'inscription d'un modèle
lorsque le dépôt Git contient des modifications non
commitées.

Ce comportement a été vérifié expérimentalement.

Deux entraînements Random Forest ont échoué en raison
d'un espace disque insuffisant. Après libération de
l'espace nécessaire, l'inscription a réussi.

Cela explique l'inversion des versions 3 et 4 par
rapport aux résultats du sujet.

Le script promote.py filtre les runs avec le statut
FINISHED afin d'exclure les entraînements échoués.

## 3. Réponses aux questions

### Q1. Pourquoi l'API de la séance 5 chargera-t-elle
### @champion et non la version 2 ?

L'alias champion désigne le modèle actuellement retenu
pour la production, indépendamment de son numéro
de version.

Lorsqu'un meilleur modèle est disponible, il suffit
de déplacer cet alias vers sa nouvelle version.

L'API peut ainsi utiliser le meilleur modèle sans
modifier son code ni inscrire un numéro de version
en dur.

### Q2. Pourquoi le challenger doit-il être un autre
### type de modèle ?

Un modèle d'un autre type apporte une alternative
reposant sur une approche d'apprentissage différente.

Cette diversité permet de disposer d'une solution
de secours susceptible de mieux se comporter lorsque
les caractéristiques des données évoluent.

Dans notre cas, HistGradientBoosting est le champion
et Random Forest est le challenger.

---

# TP4 — Détection de dérive et réentraînement continu

## 4. Simulation de nouvelles données

Le dataset est découpé chronologiquement en quatre
ensembles :

| Ensemble | Nombre de clients |
|---|---:|
| Historique | 30 000 |
| Lot 1 | 5 000 |
| Lot 2 | 5 000 |
| Lot 3 | 5 211 |
| Total | 45 211 |

## 5. Détection de dérive avec le PSI

Le Population Stability Index (PSI) permet de mesurer
les différences de distribution entre les données
historiques et les nouvelles données.

Le seuil de détection est fixé à 0.2.

### Résultats expérimentaux

| Lot | Age | Balance | Campaign | Verdict |
|---|---:|---:|---:|---|
| Lot 1 | 0.083 | 0.066 | 0.077 | Pas de dérive |
| Lot 2 | 0.116 | 0.031 | 0.056 | Pas de dérive |
| Lot 3 | 0.346 | 0.353 | 0.281 | Dérive |

Les neuf valeurs obtenues correspondent exactement
aux résultats de référence du sujet.

Seul le troisième lot présente une dérive.

## 6. Réentraînement et promotion

L'ancien modèle est entraîné uniquement sur les
30 000 clients historiques.

Le nouveau modèle est entraîné sur :

- Les 30 000 clients historiques.
- Les 5 000 clients du lot 1.
- Les 5 000 clients du lot 2.
- Les 2 605 clients de la première partition du lot 3.

Soit 42 605 clients au total.

Les deux modèles sont évalués sur les mêmes
2 606 clients restants du lot 3.

Le seuil métier est fixé à 0.1.

### Résultats expérimentaux

| Indicateur | Valeur |
|---|---:|
| Coût de l'ancien modèle | 43 100 EUR |
| Coût du nouveau modèle | 17 140 EUR |
| Économie réalisée | 25 960 EUR |
| Réduction du coût | 60.23 % |

Le nouveau modèle est strictement moins coûteux.

Il est enregistré dans MLflow sous la version 5
et reçoit automatiquement l'alias champion.

Le challenger reste Random Forest, version 4.

Le réentraînement est déclenché manuellement après
la détection de dérive dans cette expérimentation.

## 7. Réponses aux questions du sujet

### Q1. Pourquoi exclure la variable month du PSI ?

La variable month représente une information
temporelle et saisonnière.

Les lots étant découpés chronologiquement, une forte
variation de cette variable est naturellement
attendue.

Son inclusion pourrait provoquer des alertes de
dérive liées uniquement à la saisonnalité.

### Q2. Quelle règle du contrat refuse le lot 3 ?

Dans notre implémentation du TP2, le lot 3 respecte
le contrat de données.

La variable campaign est autorisée à prendre
des valeurs entières comprises entre 1 et 100.

Les statistiques observées sur le lot 3 sont :

- Nombre de clients : 5 211.
- Minimum : 1.
- Maximum : 16.
- Moyenne : 1.855498.
- Médiane : 1.

La fonction validate_bank_data ne lève aucune erreur.

Contrairement au résultat annoncé dans le sujet,
notre contrat accepte donc ce lot.

La règle exacte du contrat de référence responsable
du refus n'est pas présente dans notre implémentation.

Cette expérience montre qu'un jeu de données peut
respecter un contrat tout en présentant une dérive
statistique significative.

### Q3. Pourquoi ne pas évaluer le nouveau modèle
### sur l'intégralité du lot 3 ?

Une partie du lot 3 est utilisée pour entraîner
le nouveau modèle.

L'évaluer sur ces mêmes données introduirait
une fuite entre apprentissage et évaluation,
avec un risque d'estimation trop optimiste.

Une partition indépendante est donc réservée
à l'évaluation commune des deux modèles.

### Q4. Que compare-t-on lors de la détection
### de dérive ?

Nous comparons les distributions des variables
age, balance et campaign du dernier lot reçu
avec celles des données historiques.

Une dérive est détectée lorsqu'au moins une
variable présente un PSI supérieur à 0.2.

### Q5. Quand le nouveau modèle devient-il champion ?

Les deux modèles sont évalués sur les mêmes
clients, absents de leurs ensembles d'entraînement.

Le coût métier tient compte des appels effectués
et des clients intéressés qui n'ont pas été appelés.

Le nouveau modèle reçoit l'alias champion
uniquement si son coût est strictement inférieur
à celui de l'ancien modèle évalué.

### Q6. Les hyperparamètres sont-ils identiques
### à ceux du champion du TP3 ?

Non. Le réentraînement utilise les hyperparamètres
par défaut définis dans build_pipeline("hgb").

Au TP3, GridSearchCV avait sélectionné notamment
un learning_rate de 0.05 et un max_depth de None.

Le réentraînement ne réutilise pas explicitement
les hyperparamètres optimisés du TP3.

Il n'est pas nécessaire de refaire systématiquement
une recherche d'hyperparamètres à chaque arrivée
de nouvelles données.

Une nouvelle optimisation peut toutefois être
pertinente en cas de dérive importante ou de
dégradation des performances.

## TP4 — Partie 3 : Dérive et réentraînement

- Découpage chronologique des données.
- Simulation de l'arrivée de trois lots.
- Détection de dérive avec le PSI.
- Analyse du contrat de données.
- Réentraînement des modèles.
- Comparaison sur un ensemble d'évaluation indépendant.
- Promotion automatique selon le coût métier.
- Documentation et réponses aux six questions.

## Résultats

- Lot 1 : pas de dérive.
- Lot 2 : pas de dérive.
- Lot 3 : dérive détectée.
- Ancien modèle : 43 100 EUR.
- Nouveau modèle : 17 140 EUR.
- Réduction du coût : 60.23 %.
- Nouveau champion : version 5.

Rattrapage individuel.