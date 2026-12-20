"""Point d'entrée pour exécuter les scénarios sans interface graphique."""

from parametres import (
    VOLUME_PAR_DEFAUT_L,
    GLUCOSE_INITIAL_PAR_DEFAUT_G_L,
    POPULATION_SENSIBLE_INITIALE,
    POPULATION_RESISTANTE_INITIALE,
    DUREE_SIMULATION_H,
    PAS_TEMPS_H,
    SEUIL_EFFONDREMENT,
    PARAMETRES_IMPOSES,
)
from modeles.environnement import Environnement
from modeles.population import Population
from modeles.scenario import creer_scenarios_standard
from modeles.simulation import Simulation
from analyse.resultats import tableau_comparatif


def main():
    scenarios = creer_scenarios_standard(
        PARAMETRES_IMPOSES["mortalite_antibiotique"],
        PARAMETRES_IMPOSES["mutation"],
        PARAMETRES_IMPOSES["transfert"],
    )

    resultats = []
    for scenario in scenarios:
        environnement = Environnement(
            volume=VOLUME_PAR_DEFAUT_L,
            glucose_initial=GLUCOSE_INITIAL_PAR_DEFAUT_G_L,
        )
        population = Population(
            sensibles=POPULATION_SENSIBLE_INITIALE,
            resistantes=POPULATION_RESISTANTE_INITIALE,
        )
        simulation = Simulation(
            environnement= environnement,
            population=population,
            scenario=scenario,
            duree_h=DUREE_SIMULATION_H,
            pas_temps_h=PAS_TEMPS_H,
            seuil_effondrement=SEUIL_EFFONDREMENT,
        )
        resultats.append(simulation.run())

    tableau = tableau_comparatif(resultats)
    print("\nBILAN COMPARATIF DES SCENARIOS\n")
    print(tableau.to_string(index=False))
    tableau.to_csv("resultats_comparatifs.csv", index=False, encoding="utf-8-sig")
    print("\nFichier créé : resultats_comparatifs.csv")


if __name__ == "__main__":
    main()
