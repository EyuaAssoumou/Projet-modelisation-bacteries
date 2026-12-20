"""Orchestration temporelle de la simulation."""

import math

from mecanismes.croissance import calculer_taux_croissance, calculer_naissances
from mecanismes.mortalite import (
    calculer_taux_mortalite,
    appliquer_mortalite_naturelle,
    appliquer_antibiotique,
)
from mecanismes.ressources import calculer_demande_glucose, consommer_glucose
from mecanismes.resistance import (
    appliquer_mutation,
    appliquer_naissances_sans_mutation,
    appliquer_transfert_horizontal,
)
from parametres import PARAMETRES_BIOLOGIQUES, SEUIL_EFFONDREMENT


class Simulation:
    def __init__(self, environnement, population, scenario, duree_h,
                 pas_temps_h=0.1, parametres=None, seuil_effondrement=SEUIL_EFFONDREMENT):
        if duree_h <= 0 or pas_temps_h <= 0:
            raise ValueError("La durée et le pas de temps doivent être positifs.")
        self.environnement = environnement
        self.population = population
        self.scenario = scenario
        self.duree_h = float(duree_h)
        self.pas_temps_h = float(pas_temps_h)
        self.parametres = dict(PARAMETRES_BIOLOGIQUES if parametres is None else parametres)
        self.seuil_effondrement = float(seuil_effondrement)
        self.temps = 0.0
        self.historique = []
        self.historique_evenements = []
        self.temps_effondrement = None
        self.effondrement_atteint = False
        self._index_exposition = 0

    def _enregistrer(self, mu=0.0, mortalite=0.0):
        total = self.population.effectif_total()
        self.historique.append({
            "temps_h": self.temps,
            "sensibles": self.population.sensibles,
            "resistantes": self.population.resistantes,
            "total": total,
            "proportion_resistantes": self.population.proportion_resistantes(),
            "glucose_g_L": self.environnement.glucose,
            "mu_h": mu,
            "mortalite_h": mortalite,
        })
        if self.temps_effondrement is None and total <= self.seuil_effondrement:
            self.temps_effondrement = self.temps
            self.effondrement_atteint = True

    def _appliquer_expositions_du_temps(self):
        """Applique toute exposition prévue exactement au temps courant."""
        tol = 1e-9
        while self._index_exposition < len(self.scenario.temps_expositions):
            temps_prevu = self.scenario.temps_expositions[self._index_exposition]
            if temps_prevu > self.temps + tol:
                break
            if self.scenario.antibiotique_actif:
                donnees = appliquer_antibiotique(
                    self.population, self.scenario.mortalite_antibiotique
                )
                donnees["temps_h"] = self.temps
                donnees["evenement"] = "Exposition antibiotique"
                self.historique_evenements.append(donnees)
                self._enregistrer()
            self._index_exposition += 1

    def pas(self, duree_h: float):
        """Fait avancer le système d'un pas, éventuellement raccourci avant un événement."""
        p = self.parametres
        glucose_avant = self.environnement.glucose
        mu_theorique = calculer_taux_croissance(
            glucose_avant, p["mu_max"], p["K_s"]
        )
        mortalite = calculer_taux_mortalite(glucose_avant, p)

        demande = calculer_demande_glucose(
            self.population.effectif_total(),
            self.environnement.volume,
            mu_theorique,
            p["Y_xs"],
            p["maintenance"],
            p["masse_seche_cellule"],
        )

        # Si la demande excède le glucose disponible, on réduit proportionnellement
        # la croissance et la maintenance pendant ce dernier pas.
        demande_sur_pas = demande * duree_h
        facteur_disponibilite = 1.0
        if demande_sur_pas > glucose_avant and demande_sur_pas > 0:
            facteur_disponibilite = glucose_avant / demande_sur_pas

        mu_effectif = mu_theorique * facteur_disponibilite
        maintenance_effective = p["maintenance"] * facteur_disponibilite

        naissances_s = calculer_naissances(
            self.population.sensibles, mu_effectif, duree_h
        )
        naissances_r = calculer_naissances(
            self.population.resistantes, mu_effectif, duree_h
        )

        if self.scenario.mutation_active:
            appliquer_mutation(
                self.population, naissances_s, self.scenario.taux_mutation
            )
            self.population.resistantes += naissances_r
        else:
            appliquer_naissances_sans_mutation(
                self.population, naissances_s, naissances_r
            )

        if self.scenario.transfert_actif:
            appliquer_transfert_horizontal(
                self.population,
                mu_effectif,
                duree_h,
                self.scenario.frequence_transfert,
            )

        # Consommation calculée à partir des effectifs présents au début du pas.
        demande_effective = calculer_demande_glucose(
            self.population.sensibles + self.population.resistantes
            - naissances_s - naissances_r,
            self.environnement.volume,
            mu_effectif,
            p["Y_xs"],
            maintenance_effective,
            p["masse_seche_cellule"],
        )
        consommer_glucose(self.environnement, demande_effective, duree_h)

        appliquer_mortalite_naturelle(self.population, mortalite, duree_h)
        self.temps += duree_h
        self._enregistrer(mu_effectif, mortalite)

    def run(self) -> dict:
        """Lance la simulation et renvoie les historiques."""
        self.temps = 0.0
        self.historique = []
        self.historique_evenements = []
        self.temps_effondrement = None
        self.effondrement_atteint = False
        self._index_exposition = 0

        self._appliquer_expositions_du_temps()
        self._enregistrer()

        while self.temps < self.duree_h - 1e-10:
            prochain_evenement = None
            if (self.scenario.antibiotique_actif
                    and self._index_exposition < len(self.scenario.temps_expositions)):
                candidat = self.scenario.temps_expositions[self._index_exposition]
                if candidat >= self.temps - 1e-9:
                    prochain_evenement = candidat

            dt = min(self.pas_temps_h, self.duree_h - self.temps)
            if prochain_evenement is not None and prochain_evenement > self.temps + 1e-9:
                dt = min(dt, prochain_evenement - self.temps)

            if dt <= 1e-12:
                self._appliquer_expositions_du_temps()
                continue

            self.pas(dt)
            self._appliquer_expositions_du_temps()

        return {
            "nom_scenario": self.scenario.nom,
            "historique": list(self.historique),
            "evenements": list(self.historique_evenements),
            "temps_effondrement_h": self.temps_effondrement,
            "effondrement_atteint": self.effondrement_atteint,
            "parametres_scenario": self.scenario.obtenir_parametres(),
            "etat_final": {
                **self.population.obtenir_effectifs(),
                "glucose_g_L": self.environnement.glucose,
            },
        }

    def obtenir_resultats(self) -> dict:
        return {
            "historique": list(self.historique),
            "evenements": list(self.historique_evenements),
        }
