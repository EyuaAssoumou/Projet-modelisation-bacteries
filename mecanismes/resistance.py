"""Mutation spontanée et transfert horizontal simplifié."""

from mecanismes.croissance import calculer_generations


def appliquer_mutation(population, naissances_sensibles: float, taux_mutation: float) -> float:
    """
    Répartit les nouvelles cellules issues des sensibles :
    une fraction devient résistante selon le taux pédagogique imposé.
    Renvoie le nombre de nouvelles cellules résistantes par mutation.
    """
    nouvelles_resistantes = naissances_sensibles * taux_mutation
    nouvelles_sensibles = naissances_sensibles - nouvelles_resistantes
    population.sensibles += nouvelles_sensibles
    population.resistantes += nouvelles_resistantes
    return nouvelles_resistantes


def appliquer_naissances_sans_mutation(population, naissances_sensibles: float,
                                       naissances_resistantes: float) -> None:
    population.sensibles += naissances_sensibles
    population.resistantes += naissances_resistantes


def appliquer_transfert_horizontal(population, mu_h: float, duree_h: float,
                                   frequence_par_generation: float) -> float:
    """
    Approximation agrégée de la conjugaison.

    En présence d'au moins une donneuse résistante, une fraction de la
    population sensible est convertie par génération équivalente.
    Le transfert n'est donc pas appliqué une fois par pas informatique.
    """
    if population.resistantes <= 0 or population.sensibles <= 0:
        return 0.0

    generations = calculer_generations(mu_h, duree_h)
    if generations <= 0:
        return 0.0

    fraction_transferee = 1.0 - (1.0 - frequence_par_generation) ** generations
    fraction_transferee = min(1.0, max(0.0, fraction_transferee))
    transferees = population.sensibles * fraction_transferee
    population.sensibles -= transferees
    population.resistantes += transferees
    return transferees

