"""Représentation du milieu de culture fermé."""

from dataclasses import dataclass


@dataclass
class Environnement:
    volume: float
    glucose_initial: float
    glucose: float | None = None
    temperature: float = 37.0
    ph: float = 7.0

    def __post_init__(self):
        if self.volume <= 0:
            raise ValueError("Le volume doit être strictement positif.")
        if self.glucose_initial < 0:
            raise ValueError("La concentration initiale de glucose ne peut pas être négative.")
        if self.glucose is None:
            self.glucose = float(self.glucose_initial)
        if self.glucose < 0:
            raise ValueError("La concentration de glucose ne peut pas être négative.")

    def mettre_a_jour_glucose(self, consommation: float) -> None:
        """Retire une consommation exprimée en g/L, sans passer sous zéro."""
        self.glucose = max(0.0, self.glucose - max(0.0, consommation))

    def obtenir_etat(self) -> dict:
        return {
            "volume_L": self.volume,
            "glucose_initial_g_L": self.glucose_initial,
            "glucose_g_L": self.glucose,
            "temperature_C": self.temperature,
            "pH": self.ph,
        }
