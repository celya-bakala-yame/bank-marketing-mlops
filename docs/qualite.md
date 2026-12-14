# Qualité du code et tests automatisés — TP3

## 1. Analyse statique avec Ruff

Les règles suivantes ont été activées :

- E : erreurs de style.
- F : erreurs de code.
- I : organisation des imports.
- B : bugs potentiels.
- UP : modernisation de la syntaxe Python.

La première analyse a détecté cinq erreurs I001,
relatives à l'organisation des imports.

Ces erreurs ont été corrigées automatiquement avec Ruff.
Dix fichiers ont également été reformatés lors du premier passage.

Une mauvaise organisation des imports rend plus difficile
la distinction entre les dépendances internes, externes
et celles de la bibliothèque standard.

Résultat final : All checks passed!

## 2. Tests automatisés

Les nouveaux tests utilisent un échantillon reproductible
de 2000 observations, généré avec random_state=0.

Cet échantillon est versionné dans tests/data/bank_sample.csv.

| Fichier | Nombre de tests |
|---|---:|
| test_features.py | 5 |
| test_load.py | 2 |
| test_schema.py | 5 |
| test_pipeline.py | 12 |
| test_evaluate.py | 7 |
| test_tuning.py | 5 |
| **Total** | **36** |

## 3. Explication des tests du pipeline

| Test | Protection apportée |
|---|---|
| test_toutes_les_colonnes | Détecte les colonnes oubliées ou dupliquées. |
| test_proba_entre_0_et_1 | Empêche de produire des probabilités invalides. |
| test_normalisation_choisie | Vérifie que le scaler demandé est réellement utilisé. |
| test_deterministe | Détecte un problème de reproductibilité du modèle HGB. |
| test_categorie_inconnue | Vérifie que les catégories inédites ne bloquent pas la prédiction. |
| test_noms_inconnus | Empêche l'utilisation de modèles ou de scalers inexistants. |

## 4. Expériences de détection des bugs

Trois erreurs ont été introduites volontairement afin
de vérifier l'efficacité des tests.

### Expérience 1 — Duplication de month

Modification : ajout de month dans CATEGORIELLES,
alors que cette variable appartient déjà à TAUX_MOIS.

Test en échec : test_toutes_les_colonnes.

Erreur : AssertionError.

Résultat : 1 failed, 34 passed.

Le test détecte correctement la duplication.

### Expérience 2 — Hyperparamètre invalide

Modification : remplacement de modele__n_neighbors
par modele__k dans la grille KNN.

Test en échec : test_parametres_grille[knn].

Erreur : ValueError.

Résultat : 1 failed, 34 passed.

Le test détecte correctement le paramètre inexistant.

### Expérience 3 — Comparaison stricte du seuil

Modification : remplacement de >= par > dans cout_metier.

Résultat initial : 35 passed.

Le bug n'est pas détecté, car aucun test ne vérifie
une probabilité exactement égale au seuil.

Un nouveau cas de test est ajouté :

- Seuil : 0.2
- Coût attendu : 15 euros
- Coût obtenu avec le bug : 60 euros

Test en échec : test_cout_metier[0.2-15.0].

Résultat : 1 failed, 35 passed.

Après restauration du code correct, le nouveau test réussit.

## 5. Bilan final

Toutes les modifications volontairement incorrectes
ont été annulées.

- Ruff : All checks passed!
- Pytest : 36 passed in 4.49s.
- Tests initiaux : 12.
- Nouveaux tests : 24.

Les trois expériences démontrent l'intérêt des tests
automatisés pour prévenir les régressions et identifier
les cas limites insuffisamment couverts.