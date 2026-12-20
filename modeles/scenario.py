"""Définition des conditions expérimentales et des événements."""

from dataclasses import dataclass, field


@dataclass
class Scenario:
    nom: str
    antibiotique_actif: bool = False
    temps_expositions: list[float] = field(default_factory=list)
    mutation_active: bool = False
    transfert_actif: bool = False
    mortalite_antibiotique: float = 0.25
    taux_mutation: float = 0.10
    frequence_transfert: float = 0.01

    def __post_init__(self):
        self.temps_expositions = sorted(float(t) for t in self.temps_expositions)
        if not 0 <= self.mortalite_antibiotique <= 1:
            raise ValueError("La mortalité antibiotique doit être comprise entre 0 et 1.")
        if not 0 <= self.taux_mutation <= 1:
            raise ValueError("Le taux de mutation doit être compris entre 0 et 1.")
        if not 0 <= self.frequence_transfert <= 1:
            raise ValueError("La fréquence de transfert doit être comprise entre 0 et 1.")
        if self.temps_expositions and not self.antibiotique_actif:
            raise ValueError("Des temps d'exposition ont été fournis mais l'antibiotique est désactivé.")

    def obtenir_parametres(self) -> dict:
        return {
            "nom": self.nom,
            "antibiotique_actif": self.antibiotique_actif,
            "temps_expositions": list(self.temps_expositions),
            "mutation_active": self.mutation_active,
            "transfert_actif": self.transfert_actif,
            "mortalite_antibiotique": self.mortalite_antibiotique,
            "taux_mutation": self.taux_mutation,
            "frequence_transfert": self.frequence_transfert,
        }


def creer_scenarios_standard(mortalite_antibiotique=0.25,
                             taux_mutation=0.10,
                             frequence_transfert=0.01) -> list[Scenario]:
    """Crée des scénarios indépendants partageant les mêmes conditions initiales."""
    return [
        Scenario("Temoin sans antibiotique"),
        Scenario("Une exposition", True, [24], False, False,
                 mortalite_antibiotique, taux_mutation, frequence_transfert),
        Scenario("Expositions répétées sans résistance", True, [12, 24, 36],
                 False, False, mortalite_antibiotique, taux_mutation, frequence_transfert),
        Scenario("Expositions répétées + mutation", True, [12, 24, 36],
                 True, False, mortalite_antibiotique, taux_mutation, frequence_transfert),
        Scenario("Expositions répétées + mutation + transfert", True, [12, 24, 36],
                 True, True, mortalite_antibiotique, taux_mutation, frequence_transfert),
        Scenario("Résistance puis nouvelles expositions", True, [48, 60],
                 True, True, mortalite_antibiotique, taux_mutation, frequence_transfert),
    ]
