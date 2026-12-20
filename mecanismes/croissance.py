"""Fonctions décrivant la croissance bactérienne."""

import math


def calculer_taux_croissance(glucose_g_l: float, mu_max: float, k_s: float) -> float:
    """Taux spécifique de croissance selon Monod, en h^-1."""
    if glucose_g_l <= 0:
        return 0.0
    return mu_max * glucose_g_l / (k_s + glucose_g_l)


def calculer_naissances(effectif: float, mu: float, duree_h: float) -> float:
    """
    Nombre théorique de nouvelles cellules sur un pas.
    Hypothèse : taux spécifique constant pendant le pas.
    """
    if effectif <= 0 or mu <= 0 or duree_h <= 0:
        return 0.0
    return effectif * math.expm1(mu * duree_h)


def calculer_generations(mu: float, duree_h: float) -> float:
    """Nombre de générations équivalentes pendant un pas."""
    if mu <= 0 or duree_h <= 0:
        return 0.0
    return mu * duree_h / math.log(2)
