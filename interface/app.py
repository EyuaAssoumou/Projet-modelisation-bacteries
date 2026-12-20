"""Interface interactive Streamlit de BacteriaLab."""

import sys
from pathlib import Path

RACINE = Path(__file__).resolve().parents[1]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

import streamlit as st

from parametres import (
    VOLUME_PAR_DEFAUT_L,
    GLUCOSE_INITIAL_PAR_DEFAUT_G_L,
    POPULATION_SENSIBLE_INITIALE,
    POPULATION_RESISTANTE_INITIALE,
    DUREE_SIMULATION_H,
    PAS_TEMPS_H,
    SEUIL_EFFONDREMENT,
    PARAMETRES_BIOLOGIQUES,
    PARAMETRES_IMPOSES,
)
from modeles.environnement import Environnement
from modeles.population import Population
from modeles.scenario import Scenario, creer_scenarios_standard
from modeles.simulation import Simulation
from analyse.resultats import tableau_comparatif, tableau_evenements
from analyse.visualisation import (
    tracer_population,
    tracer_glucose,
    tracer_resistance,
    comparer_populations,
)

st.set_page_config(page_title="BacteriaLab", page_icon="🧫", layout="wide")
st.title("BacteriaLab")
st.caption("Simulation de la dynamique d'une population d'Escherichia coli en milieu fermé")

with st.sidebar:
    st.header("Conditions initiales")
    volume = st.number_input("Volume du milieu (L)", min_value=0.001,
                             value=VOLUME_PAR_DEFAUT_L, step=0.1, format="%.3f")
    glucose = st.number_input("Glucose initial (g/L)", min_value=0.0,
                              value=GLUCOSE_INITIAL_PAR_DEFAUT_G_L, step=0.005,
                              format="%.4f")
    sensibles_init = st.number_input("Bactéries sensibles initiales",
                                     min_value=0.0, value=POPULATION_SENSIBLE_INITIALE,
                                     step=100000.0, format="%.0f")
    resistantes_init = st.number_input("Bactéries résistantes initiales",
                                       min_value=0.0, value=POPULATION_RESISTANTE_INITIALE,
                                       step=1000.0, format="%.0f")
    duree = st.number_input("Durée de simulation (h)", min_value=1.0,
                            value=DUREE_SIMULATION_H, step=1.0)
    pas = st.number_input("Pas de temps maximal (h)", min_value=0.001,
                          value=PAS_TEMPS_H, step=0.05, format="%.3f")
    seuil = st.number_input("Seuil d'effondrement (cellules théoriques)",
                            min_value=0.0, value=SEUIL_EFFONDREMENT, format="%.1f")

st.subheader("Paramètres biologiques de référence")
c1, c2, c3, c4 = st.columns(4)
c1.metric("μmax", f"{PARAMETRES_BIOLOGIQUES['mu_max']:.4f} h⁻¹")
c2.metric("Ks", f"{PARAMETRES_BIOLOGIQUES['K_s']:.4f} g/L")
c3.metric("Rendement biomasse", f"{PARAMETRES_BIOLOGIQUES['Y_xs']:.4f} g/g")
c4.metric("Masse sèche / cellule", f"{PARAMETRES_BIOLOGIQUES['masse_seche_cellule']:.2e} g")

st.caption(
    "Les paramètres biologiques de référence sont fixes dans cette version. "
    "Les fréquences de mutation (10 %), de transfert (1/100 par génération) "
    "et la mortalité antibiotique (25 %) sont des valeurs pédagogiques imposées."
)

onglet_simulation, onglet_comparaison, onglet_methodologie = st.tabs(
    ["Simulation", "Comparaison", "Méthodologie"]
)

with onglet_simulation:
    st.subheader("Configuration du scénario")
    choix = st.selectbox(
        "Scénario",
        [
            "Témoin sans antibiotique",
            "Une exposition",
            "Expositions répétées sans résistance",
            "Expositions répétées + mutation",
            "Expositions répétées + mutation + transfert",
            "Résistance puis nouvelles expositions",
            "Personnalisé",
        ],
    )

    configurations = {
        "Témoin sans antibiotique": (False, False, False, []),
        "Une exposition": (True, False, False, [24.0]),
        "Expositions répétées sans résistance": (True, False, False, [12.0, 24.0, 36.0]),
        "Expositions répétées + mutation": (True, True, False, [12.0, 24.0, 36.0]),
        "Expositions répétées + mutation + transfert": (True, True, True, [12.0, 24.0, 36.0]),
        "Résistance puis nouvelles expositions": (True, True, True, [48.0, 60.0]),
    }

    if choix == "Personnalisé":
        antibiotique = st.checkbox("Activer l'antibiotique", value=True)
        mutation = st.checkbox("Activer les mutations", value=True)
        transfert = st.checkbox("Activer le transfert horizontal", value=True)
        temps_expositions = st.multiselect(
            "Temps des expositions (h)",
            options=[float(x) for x in range(6, int(duree) + 1, 6)],
            default=[12.0, 24.0, 36.0],
            disabled=not antibiotique,
        )
        if not antibiotique:
            temps_expositions = []
    else:
        antibiotique, mutation, transfert, temps_expositions = configurations[choix]
        temps_expositions = [t for t in temps_expositions if t <= duree]
        st.write(f"Mutation : **{'activée' if mutation else 'désactivée'}**")
        st.write(f"Transfert horizontal : **{'activé' if transfert else 'désactivé'}**")
        st.write(f"Expositions prévues : **{temps_expositions or 'aucune'}**")

    if st.button("Lancer la simulation", type="primary"):
        scenario = Scenario(
            nom=choix,
            antibiotique_actif=antibiotique,
            temps_expositions=temps_expositions,
            mutation_active=mutation,
            transfert_actif=transfert,
            mortalite_antibiotique=PARAMETRES_IMPOSES["mortalite_antibiotique"],
            taux_mutation=PARAMETRES_IMPOSES["mutation"],
            frequence_transfert=PARAMETRES_IMPOSES["transfert"],
        )
        environnement = Environnement(volume=volume, glucose_initial=glucose)
        population = Population(sensibles_init, resistantes_init)
        simulation = Simulation(
            environnement, population, scenario, duree, pas,
            seuil_effondrement=seuil,
        )
        resultat = simulation.run()
        st.session_state["dernier_resultat"] = resultat

    resultat = st.session_state.get("dernier_resultat")
    if resultat:
        st.subheader("Résultats")
        final = resultat["etat_final"]
        k1, k2, k3, k4 = st.columns(4)
        k1.metric("Population finale", f"{final['total']:.3g}")
        k2.metric("Sensibles finales", f"{final['sensibles']:.3g}")
        k3.metric("Résistantes finales", f"{final['resistantes']:.3g}")
        k4.metric("Part résistante", f"{100 * final['proportion_resistantes']:.2f} %")
        if resultat["temps_effondrement_h"] is None:
            st.info("Le seuil d'effondrement n'a pas été atteint pendant la simulation.")
        else:
            st.write(f"Premier passage sous le seuil : **{resultat['temps_effondrement_h']:.2f} h**")

        gauche, droite = st.columns(2)
        with gauche:
            st.pyplot(tracer_population(resultat), clear_figure=True)
            st.pyplot(tracer_glucose(resultat), clear_figure=True)
        with droite:
            st.pyplot(tracer_resistance(resultat), clear_figure=True)
            st.subheader("Dénombrement après chaque exposition")
            evenements = tableau_evenements(resultat)
            if evenements.empty:
                st.write("Aucune exposition antibiotique dans ce scénario.")
            else:
                st.dataframe(evenements, use_container_width=True)

with onglet_comparaison:
    st.write(
        "Chaque scénario est relancé avec les mêmes conditions initiales. "
        "Les états finaux d'une simulation ne sont pas réutilisés comme états initiaux d'une autre."
    )
    if st.button("Comparer les six scénarios"):
        scenarios = creer_scenarios_standard(
            PARAMETRES_IMPOSES["mortalite_antibiotique"],
            PARAMETRES_IMPOSES["mutation"],
            PARAMETRES_IMPOSES["transfert"],
        )
        resultats = []
        for scenario in scenarios:
            env = Environnement(volume=volume, glucose_initial=glucose)
            pop = Population(sensibles_init, resistantes_init)
            sim = Simulation(env, pop, scenario, duree, pas, seuil_effondrement=seuil)
            resultats.append(sim.run())
        st.session_state["resultats_comparaison"] = resultats

    resultats_comparaison = st.session_state.get("resultats_comparaison")
    if resultats_comparaison:
        st.dataframe(tableau_comparatif(resultats_comparaison), use_container_width=True)
        st.pyplot(comparer_populations(resultats_comparaison), clear_figure=True)

with onglet_methodologie:
    st.markdown("""
    **Modèle de croissance :** loi de Monod, avec glucose comme substrat limitant.

    **Variables suivies :** effectifs de bactéries sensibles et résistantes. La biomasse
    n'est utilisée que comme intermédiaire pour convertir la consommation de glucose.

    **Ressources :** consommation liée à la croissance et à la maintenance cellulaire.

    **Mutation :** 10 % des nouvelles cellules issues des bactéries sensibles deviennent
    résistantes (valeur pédagogique imposée, non représentative d'une fréquence réelle).

    **Transfert horizontal :** 1 % des bactéries sensibles par génération équivalente,
    en présence de bactéries résistantes (approximation agrégée de la conjugaison).

    **Antibiotique :** à chaque événement, 25 % des bactéries sensibles présentes sont
    éliminées ; les résistantes sont supposées totalement protégées.

    **Famine :** après épuisement du glucose, une mortalité exponentielle est appliquée.
    Le taux choisi est une valeur de référence issue d'une étude de survie en carence
    carbonée ; son application est une simplification du modèle.
    """)
