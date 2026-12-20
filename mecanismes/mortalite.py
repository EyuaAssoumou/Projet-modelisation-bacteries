"""Mortalité naturelle de famine et mortalité induite par l'antibiotique."""


def calculer_taux_mortalite(glucose_g_l: float, parametres: dict) -> float:
    """
    La mortalité de famine n'est activée qu'après épuisement du glucose.
    Le taux choisi correspond à une valeur basse observée en condition de
    carence carbonée ; son application à ce modèle reste une simplification.
    """
    seuil = parametres["seuil_glucose_epuise"]
    if glucose_g_l <= seuil:
        return parametres["mortalite_famine"]
    return 0.0


def appliquer_mortalite_naturelle(population, taux_h: float, duree_h: float) -> None:
    """Applique une mortalité exponentielle identique aux deux compartiments."""
    import math
    facteur_survie = math.exp(-max(0.0, taux_h) * max(0.0, duree_h))
    population.sensibles *= facteur_survie
    population.resistantes *= facteur_survie


def appliquer_antibiotique(population, mortalite: float) -> dict:
    """Élimine la fraction imposée des bactéries sensibles uniquement."""
    avant_s = population.sensibles
    avant_r = population.resistantes
    population.sensibles *= (1.0 - mortalite)
    return {
        "sensibles_avant": avant_s,
        "resistantes_avant": avant_r,
        "total_avant": avant_s + avant_r,
        "sensibles_apres": population.sensibles,
        "resistantes_apres": population.resistantes,
        "total_apres": population.effectif_total(),
    }
