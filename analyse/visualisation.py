"""Graphiques Matplotlib utilisés par le script et l'interface Streamlit."""

import matplotlib.pyplot as plt
import pandas as pd


def tracer_population(resultat: dict):
    df = pd.DataFrame(resultat.get("historique", []))
    fig, ax = plt.subplots(figsize=(9, 5))
    if not df.empty:
        ax.plot(df["temps_h"], df["sensibles"], label="Sensibles")
        ax.plot(df["temps_h"], df["resistantes"], label="Résistantes")
        ax.plot(df["temps_h"], df["total"], label="Population totale", linewidth=2)
        ax.set_yscale("log")
    ax.set_xlabel("Temps (h)")
    ax.set_ylabel("Effectif bactérien (cellules théoriques)")
    ax.set_title(f"Dynamique de population — {resultat.get('nom_scenario', '')}")
    ax.grid(True, which="both", alpha=0.25)
    ax.legend()
    fig.tight_layout()
    return fig


def tracer_glucose(resultat: dict):
    df = pd.DataFrame(resultat.get("historique", []))
    fig, ax = plt.subplots(figsize=(9, 4))
    if not df.empty:
        ax.plot(df["temps_h"], df["glucose_g_L"], label="Glucose")
    ax.set_xlabel("Temps (h)")
    ax.set_ylabel("Concentration de glucose (g/L)")
    ax.set_title("Consommation du glucose")
    ax.grid(True, alpha=0.25)
    ax.legend()
    fig.tight_layout()
    return fig


def tracer_resistance(resultat: dict):
    df = pd.DataFrame(resultat.get("historique", []))
    fig, ax = plt.subplots(figsize=(9, 4))
    if not df.empty:
        ax.plot(df["temps_h"], 100 * df["proportion_resistantes"])
    ax.set_xlabel("Temps (h)")
    ax.set_ylabel("Bactéries résistantes (%)")
    ax.set_ylim(0, 100)
    ax.set_title("Évolution de la proportion résistante")
    ax.grid(True, alpha=0.25)
    fig.tight_layout()
    return fig


def comparer_populations(resultats: list[dict]):
    fig, ax = plt.subplots(figsize=(10, 5))
    for resultat in resultats:
        df = pd.DataFrame(resultat.get("historique", []))
        if not df.empty:
            ax.plot(df["temps_h"], df["total"], label=resultat.get("nom_scenario", ""))
    ax.set_yscale("log")
    ax.set_xlabel("Temps (h)")
    ax.set_ylabel("Population totale (cellules théoriques)")
    ax.set_title("Comparaison des scénarios")
    ax.grid(True, which="both", alpha=0.25)
    ax.legend(fontsize=8)
    fig.tight_layout()
    return fig
