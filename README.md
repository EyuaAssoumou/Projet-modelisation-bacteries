# Projet modélisation bactéries

Simulation en Python de la dynamique d'une population d'*Escherichia coli* en milieu fermé : croissance bactérienne, exposition aux antibiotiques, mutations spontanées et transfert horizontal de résistance. Interface Streamlit interactive pour visualiser et comparer différents scénarios biologiques.

## Objectif

Étudier l'évolution d'une population d'*E. coli* dans un milieu non renouvelé et comparer l'effet de l'épuisement des ressources, des expositions antibiotiques, de l'apparition de résistances et de leur transfert horizontal.

## Modèle biologique

La population est suivie par effectifs :
- `sensibles` : bactéries sensibles à l'antibiotique ;
- `resistantes` : bactéries résistantes ;
- `total` : somme des deux compartiments.

La croissance spécifique suit la loi de Monod :

\[
\mu(S)=\mu_{\max}\frac{S}{K_S+S}
\]

La consommation de glucose est calculée à partir de la biomasse estimée par le nombre de cellules et leur masse sèche moyenne. Elle comprend une consommation associée à la croissance et une consommation de maintenance.

Les paramètres expérimentaux de référence proviennent d'Özbek et Lovitt (1998), pour *E. coli* K-12 (9481) en culture aérobie discontinue :
- \(\mu_{\max}=0,7811\ \mathrm{h}^{-1}\) ;
- \(K_S=0,0137\ \mathrm{g/L}\) ;
- \(Y_{X/S}=0,4733\ \mathrm{g\ biomasse/g\ glucose}\) ;
- coefficient de maintenance \(m=0,0315\ \mathrm{g\ glucose/(g\ biomasse\cdot h)}\).

Pour convertir les effectifs en biomasse, le modèle utilise une masse sèche de référence de \(2,8\times10^{-13}\) g par cellule. Cette valeur est rapportée pour *E. coli* B/r en croissance exponentielle à 37 °C en milieu minimal au glucose. La conversion combine donc des données de souches différentes et constitue une approximation.

## Hypothèses pédagogiques imposées

- 10 % des nouvelles cellules issues des sensibles deviennent résistantes par mutation.
- Le transfert horizontal convertit une fraction de 1 % des sensibles par génération équivalente en présence de bactéries résistantes.
- Chaque exposition antibiotique élimine 25 % des bactéries sensibles présentes juste avant le traitement.
- Les bactéries résistantes sont supposées totalement protégées contre l'antibiotique considéré.
- Après épuisement du glucose, une mortalité de famine est appliquée. Le taux de référence est issu d'une étude de survie en carence carbonée ; son emploi dans cette simulation reste une simplification.

Les fréquences de mutation et de transfert sont des valeurs imposées pour l'exercice et ne représentent pas des fréquences biologiques réalistes.

## Scénarios

1. Témoin sans antibiotique.
2. Une exposition antibiotique.
3. Expositions répétées sans résistance.
4. Expositions répétées avec mutation.
5. Expositions répétées avec mutation et transfert horizontal.
6. Apparition de résistance suivie de nouvelles expositions.

Chaque scénario indépendant repart des mêmes conditions initiales.

## Installation

Python 3.10 ou plus récent est recommandé.

```bash
git clone https://github.com/VOTRE_COMPTE/BacteriaLab.git
cd BacteriaLab
python -m venv .venv
```

Activation de l'environnement :

```bash
# Windows
.venv\Scripts\activate

# macOS / Linux
source .venv/bin/activate
```

Installation des dépendances :

```bash
pip install -r requirements.txt
```

## Lancement

Interface interactive :

```bash
streamlit run interface/app.py
```

Simulation en ligne de commande :

```bash
python main.py
```

Le script principal affiche un tableau comparatif et génère `resultats_comparatifs.csv`.

## Architecture

```text
BacteriaLab/
├── main.py
├── parametres.py
├── modeles/
│   ├── environnement.py
│   ├── population.py
│   ├── scenario.py
│   └── simulation.py
├── mecanismes/
│   ├── croissance.py
│   ├── mortalite.py
│   ├── ressources.py
│   └── resistance.py
├── analyse/
│   ├── resultats.py
│   └── visualisation.py
└── interface/
    └── app.py
```

## Limites

Le modèle suit des effectifs agrégés et non des bactéries individuelles. Il suppose des paramètres de croissance identiques pour les bactéries sensibles et résistantes, n'intègre pas de coût de résistance et représente la conjugaison sans simuler les contacts entre cellules. La masse sèche moyenne est considérée constante alors qu'elle dépend du taux de croissance. Le modèle ne décrit pas explicitement les toxines ni le recyclage de la biomasse morte.

La durée de référence est de 2 500 h (environ 104 jours), car le taux de mortalité retenu en famine est faible (0,25 jour⁻¹) : une fenêtre de 72 h ne suffit pas à faire passer l'effectif théorique sous le seuil d'une cellule. Le seuil d'effondrement est un seuil numérique opérationnel, et non une limite expérimentale de détection. Les effectifs issus du modèle peuvent être fractionnaires : ils représentent des effectifs théoriques moyens.

Ce programme est un outil pédagogique de modélisation et ne permet pas de prédire une réponse clinique à un traitement antibiotique.

## Références

1. Özbek, B. & Lovitt, R. W. (1998). Determination of the kinetic parameters of *Escherichia coli* K12 (9481) in batch and continuous cultures. *Arabian Journal for Science and Engineering*, 23, 47–55.
2. Neidhardt, F. C., Ingraham, J. L. & Schaechter, M. (1990). *Physiology of the Bacterial Cell*. Sinauer Associates. Masse sèche de référence reprise notamment dans Feist et al. (2007), reconstruction métabolique iAF1260 : https://doi.org/10.1038/msb4100155
3. *Slower growth of Escherichia coli leads to longer survival in carbon starvation due to a decrease in the maintenance rate* (2020). *Molecular Systems Biology*. https://doi.org/10.15252/msb.20209478
