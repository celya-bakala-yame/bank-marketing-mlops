from collections.abc import Iterable

import numpy as np
from numpy.typing import ArrayLike


def cout_metier(
    y_true: ArrayLike,
    proba: ArrayLike,
    seuil: float,
    cout_appel: float = 5.0,
    cout_manque: float = 50.0,
) -> float:
    """Calcule le coût total des décisions commerciales."""

    if not 0 <= seuil <= 1:
        raise ValueError("Le seuil doit être compris entre 0 et 1.")

    y = np.asarray(y_true)
    appels = np.asarray(proba) >= seuil
    manques = (y == 1) & ~appels

    return float(
        cout_appel * appels.sum()
        + cout_manque * manques.sum()
    )


def meilleur_seuil(
    y_true: ArrayLike,
    proba: ArrayLike,
    seuils: Iterable[float],
) -> tuple[float, float]:
    """Recherche le seuil minimisant le coût métier."""

    resultats = [
        (float(s), cout_metier(y_true, proba, s))
        for s in seuils
    ]

    return min(resultats, key=lambda x: x[1])