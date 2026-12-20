"""Construction des tableaux de synthèse."""

import pandas as pd


def tableau_historique(resultat: dict) -> pd.DataFrame:
    return pd.DataFrame(resultat.get("historique", []))


def tableau_evenements(resultat: dict) -> pd.DataFrame:
    return pd.DataFrame(resultat.get("evenements", []))


def bilan_scenario(resultat: dict) -> dict:
    historique = resultat.get("historique", [])
    final = resultat.get("etat_final", {})
    derniere_ligne = historique[-1] if historique else {}
    total = final.get("total", 0.0)
    return {
        "Scénario": resultat.get("nom_scenario", ""),
        "Population finale": total,
        "Bactéries sensibles finales": final.get("sensibles", 0.0),
        "Bactéries résistantes finales": final.get("resistantes", 0.0),
        "Résistantes (%)": 100 * final.get("proportion_resistantes", 0.0),
        "Glucose restant (g/L)": final.get("glucose_g_L", 0.0),
        "Temps d'effondrement (h)": resultat.get("temps_effondrement_h"),
        "Nombre d'expositions": len(resultat.get("evenements", [])),
    }


def tableau_comparatif(resultats: list[dict]) -> pd.DataFrame:
    return pd.DataFrame([bilan_scenario(r) for r in resultats])
