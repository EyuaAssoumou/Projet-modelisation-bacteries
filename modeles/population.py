"""Effectifs de bactéries sensibles et résistantes."""

from dataclasses import dataclass


@dataclass
class Population:
    sensibles: float
    resistantes: float
    sensibles_initiales: float | None = None
    resistantes_initiales: float | None = None

    def __post_init__(self):
        if self.sensibles < 0 or self.resistantes < 0:
            raise ValueError("Les effectifs ne peuvent pas être négatifs.")
        if self.sensibles_initiales is None:
            self.sensibles_initiales = float(self.sensibles)
        if self.resistantes_initiales is None:
            self.resistantes_initiales = float(self.resistantes)

    def effectif_total(self) -> float:
        return self.sensibles + self.resistantes

    def proportion_resistantes(self) -> float:
        total = self.effectif_total()
        return self.resistantes / total if total > 0 else 0.0

    def proportion_sensibles(self) -> float:
        total = self.effectif_total()
        return self.sensibles / total if total > 0 else 0.0

    def obtenir_effectifs(self) -> dict:
        return {
            "sensibles": self.sensibles,
            "resistantes": self.resistantes,
            "total": self.effectif_total(),
            "proportion_resistantes": self.proportion_resistantes(),
        }
