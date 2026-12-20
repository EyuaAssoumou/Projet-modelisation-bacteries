"""Consommation du glucose à partir des effectifs bactériens."""

def calculer_demande_glucose(
    effectif_total: float,
    volume_l: float,
    mu_h: float,
    rendement_biomasse: float,
    maintenance: float,
    masse_seche_cellule: float,
) -> float:
    """
    Demande de glucose en g/L/h.

    X = N * masse sèche moyenne / volume
    qS = (mu / Y_XS + maintenance) * X

    Y_XS : g biomasse sèche / g glucose
    maintenance : g glucose / (g biomasse sèche . h)
    """
    if volume_l <= 0 or rendement_biomasse <= 0:
        raise ValueError("Le volume et le rendement doivent être strictement positifs.")
    biomasse_g_l = effectif_total * masse_seche_cellule / volume_l
    consommation_croissance = (mu_h / rendement_biomasse) * biomasse_g_l
    consommation_maintenance = maintenance * biomasse_g_l
    return max(0.0, consommation_croissance + consommation_maintenance)


def consommer_glucose(environnement, demande_g_l_h: float, duree_h: float) -> float:
    """Consomme le glucose disponible et renvoie la quantité consommée en g/L."""
    consommation = min(environnement.glucose, max(0.0, demande_g_l_h * duree_h))
    environnement.mettre_a_jour_glucose(consommation)
    return consommation
