"""
Paramètres biologiques et paramètres de simulation.

Les valeurs issues de la littérature sont séparées des hypothèses pédagogiques.
Les unités sont indiquées dans les noms ou les commentaires.
"""

# Paramètres expérimentaux : E. coli K-12 (9481), culture aérobie discontinue
# Özbek & Lovitt (1998)
MU_MAX_H = 0.7811                  # h^-1
K_S_G_L = 0.0137                  # g glucose / L
Y_XS_G_G = 0.4733                 # g biomasse sèche / g glucose
MAINTENANCE_G_G_H = 0.0315        # g glucose / (g biomasse sèche . h)

# Conversion approximative biomasse -> effectif.
# Valeur de référence : E. coli B/r en croissance exponentielle,
# 37 °C, milieu minimal au glucose (Neidhardt et al., 1990).
MASSE_SECHE_CELLULE_G = 2.8e-13   # g / cellule
RENDEMENT_CELLULES_G = Y_XS_G_G / MASSE_SECHE_CELLULE_G  # cellules / g glucose

# Mortalité en carence carbonée : borne basse rapportée dans une étude
# sur E. coli K-12 en condition de starvation.
# Ici, elle n'est appliquée qu'après épuisement du glucose.
MORTALITE_FAMINE_JOUR = 0.25      # jour^-1
MORTALITE_FAMINE_H = MORTALITE_FAMINE_JOUR / 24.0  # h^-1

# Valeurs imposées pour le modèle pédagogique (pas des fréquences biologiques réalistes)
TAUX_MUTATION_IMPOSE = 0.10       # fraction des nouvelles cellules issues de sensibles
FREQUENCE_TRANSFERT_IMPOSE = 0.01 # fraction transférée par génération, approximation
MORTALITE_ANTIBIOTIQUE = 0.25     # fraction des sensibles éliminées par exposition

# Conditions initiales illustratives
VOLUME_PAR_DEFAUT_L = 1.0
GLUCOSE_INITIAL_PAR_DEFAUT_G_L = 0.020  # 20 mg/L = 0,020 g/L
POPULATION_SENSIBLE_INITIALE = 1_000_000.0
POPULATION_RESISTANTE_INITIALE = 0.0

DUREE_SIMULATION_H = 2500.0
PAS_TEMPS_H = 0.1
SEUIL_EFFONDREMENT = 1.0          # seuil opérationnel : moins d'une cellule théorique

# Seuil numérique pour considérer le glucose comme épuisé.
SEUIL_GLUC0SE_EPUISE_G_L = 1e-12

PARAMETRES_BIOLOGIQUES = {
    "mu_max": MU_MAX_H,
    "K_s": K_S_G_L,
    "Y_xs": Y_XS_G_G,
    "maintenance": MAINTENANCE_G_G_H,
    "masse_seche_cellule": MASSE_SECHE_CELLULE_G,
    "rendement_cellules_g": RENDEMENT_CELLULES_G,
    "mortalite_famine": MORTALITE_FAMINE_H,
    "seuil_glucose_epuise": SEUIL_GLUC0SE_EPUISE_G_L,
}

PARAMETRES_IMPOSES = {
    "mutation": TAUX_MUTATION_IMPOSE,
    "transfert": FREQUENCE_TRANSFERT_IMPOSE,
    "mortalite_antibiotique": MORTALITE_ANTIBIOTIQUE,
}

SOURCES = {
    "croissance": (
        "Ozbek, B. & Lovitt, R. W. (1998). Determination of the kinetic "
        "parameters of Escherichia coli K12 (9481) in batch and continuous cultures. "
        "Arabian Journal for Science and Engineering, 23, 47-55."
    ),
    "masse_cellulaire": (
        "Neidhardt, F. C., Ingraham, J. L. & Schaechter, M. (1990). "
        "Physiology of the Bacterial Cell. Sinauer Associates. "
        "Valeur de référence reprise dans la reconstruction métabolique "
        "E. coli iAF1260 (Feist et al., 2007)."
    ),
    "mortalite_famine": (
        "Slower growth of Escherichia coli leads to longer survival in carbon "
        "starvation due to a decrease in the maintenance rate (2020), "
        "Molecular Systems Biology. DOI: 10.15252/msb.20209478."
    ),
}

