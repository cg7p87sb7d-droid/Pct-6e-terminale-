"""The starter content of the base, inserted at the first start when the table is empty.

Each level carries a few chapters with a fiche and a corrected exercise: enough to show the app,
to be extended from the admin page.
"""

from db.models.pc_content import PCContent

# (level, chapter, kind, title, body, answer)
SEED: list[tuple[str, str, str, str, str, str | None]] = [
    ("6e", "Matière et matière", "fiche", "Les états de la matière",
     "La matière existe sous trois états : solide, liquide et gazeux.\n"
     "- Solide : forme propre, volume propre.\n"
     "- Liquide : pas de forme propre, volume propre.\n"
     "- Gaz : ni forme ni volume propres.\n"
     "Les changements d'état : fusion (solide → liquide), solidification, vaporisation (liquide → gaz), liquéfaction, sublimation.",
     None),
    ("6e", "Matière et matière", "exercise", "Changements d'état",
     "On sort un glaçon du congélateur et on le laisse dans un verre sur la table.\n"
     "1) Nommer le changement d'état observé.\n"
     "2) Que devient le volume d'eau pendant ce changement ?",
     "1) C'est la fusion (solide → liquide).\n"
     "2) Le volume reste identique : la masse ne change pas, seule la forme change (le liquide épouse le verre)."),
    ("6e", "La lumière", "fiche", "Sources de lumière et trajets",
     "Une source de lumière produit sa propre lumière (Soleil, lampe, boule). Un objet éclairé renvoie la lumière.\n"
     "Dans un milieu transparent et homogène, la lumière se propage en ligne droite.\n"
     "Vitesse de la lumière : environ 300 000 km/s dans le vide.",
     None),
    ("6e", "La lumière", "exercise", "Distance parcourue par la lumière",
     "La lumière met environ 8 minutes pour venir du Soleil à la Terre.\n"
     "Calculer approximativement la distance Soleil-Terre.",
     "V = 300 000 km/s ; t = 8 min = 480 s.\n"
     "d = V × t = 300 000 × 480 = 144 000 000 km, soit environ 150 millions de km."),
    ("5e", "L'eau et les solutions", "fiche", "Mélange et dissolution",
     "Un mélange homogène a le même aspect partout (eau + sel). Un mélange hétérogène montre plusieurs phases (eau + huile).\n"
     "Dissoudre du sel dans l'eau donne une solution : le sel est le soluté, l'eau le solvant.\n"
     "Une solution est saturée quand on ne peut plus dissoudre de soluté.",
     None),
    ("5e", "L'eau et les solutions", "exercise", "Solution saturée",
     "On verse du sucre dans 100 mL d'eau et on agit. À 30 g, le sucre ne se dissout plus.\n"
     "1) Comment appelle-t-on cette solution ?\n"
     "2) Que peut-on faire pour dissoudre davantage de sucre ?",
     "1) C'est une solution saturée en sucre.\n"
     "2) Chauffer l'eau (la solubilité augmente avec la température) ou ajouter de l'eau."),
    ("5e", "Électricité", "fiche", "Le circuit électrique simple",
     "Un circuit simple comporte : un générateur, des fils de connexion et un récepteur (lampe).\n"
     "Le circuit doit être fermé pour que la lampe brille. Un interrupteur ouvre ou ferme le circuit.\n"
     "En série, les dipôles sont placés l'un après l'autre ; en dérivation, ils sont branchés en parallèle.",
     None),
    ("5e", "Électricité", "exercise", "Lampe qui ne brille pas",
     "Un circuit en série contient une pile, deux lampes et un interrupteur fermé. Une lampe est grillée.\n"
     "Que se passe-t-il pour l'autre lampe ? Justifier.",
     "L'autre lampe ne brille pas : dans un circuit en série, une lampe grillée ouvre le circuit, plus aucun courant ne circule."),
    ("4e", "Atomes et molécules", "fiche", "Atomes, molécules, ions",
     "Un atome a un noyau (protons + neutrons) et des électrons autour. Il est électriquement neutre.\n"
     "Une molécule est un assemblage d'atomes (H2O : 2 hydrogènes + 1 oxygène).\n"
     "Un ion est un atome qui a gagné (anion, charge -) ou perdu (cation, charge +) des électrons.",
     None),
    ("4e", "Atomes et molécules", "exercise", "Formules simples",
     "Donner la composition des molécules suivantes : CO2, NH3, O2.",
     "CO2 : 1 atome de carbone et 2 atomes d'oxygène (dioxyde de carbone).\n"
     "NH3 : 1 atome d'azote et 3 atomes d'hydrogène (ammoniac).\n"
     "O2 : 2 atomes d'oxygène (dioxygène)."),
    ("4e", "La gravitation", "fiche", "Poids et masse",
     "La masse (kg) mesure la quantité de matière : elle ne change pas.\n"
     "Le poids (N) est la force d'attraction : P = m × g, avec g ≈ 9,8 N/kg sur Terre.\n"
     "Le poids varie selon l'astre : sur la Lune, g ≈ 1,6 N/kg.",
     None),
    ("4e", "La gravitation", "exercise", "Poids d'un élève",
     "Un élève de 50 kg va sur la Lune. Calculer son poids sur Terre puis sur la Lune (g_Terre = 9,8 N/kg ; g_Lune = 1,6 N/kg).",
     "Sur Terre : P = m × g = 50 × 9,8 = 490 N.\n"
     "Sur la Lune : P = 50 × 1,6 = 80 N.\n"
     "Sa masse reste 50 kg partout."),
    ("3e", "Mouvements et forces", "fiche", "Vitesse et mouvement",
     "Vitesse moyenne : v = d / t (m/s ou km/h). Conversion : m/s × 3,6 = km/h.\n"
     "Le mouvement est rectiligne (ligne droite), circulaire (cercle) ou quelconque ; uniforme si la vitesse est constante.\n"
     "Les forces se représentent par une flèche : point d'application, direction, sens, intensité (N).",
     None),
    ("3e", "Mouvements et forces", "exercise", "Vitesse d'une voiture",
     "Une voiture parcourt 180 km en 2 h. Calculer sa vitesse moyenne en km/h puis en m/s.",
     "v = d / t = 180 / 2 = 90 km/h.\n"
     "En m/s : 90 / 3,6 = 25 m/s."),
    ("3e", "Électricité", "fiche", "Tension, intensité, loi d'Ohm",
     "Tension U en volts (V), mesurée par un voltmètre en dérivation.\n"
     "Intensité I en ampères (A), mesurée par un ampèremètre en série.\n"
     "Loi d'Ohm pour un résistor : U = R × I (R en ohms).",
     None),
    ("3e", "Électricité", "exercise", "Loi d'Ohm",
     "Un résistor de 220 Ω est traversé par un courant de 0,05 A. Calculer la tension à ses bornes.",
     "U = R × I = 220 × 0,05 = 11 V."),
    ("2nde", "Mécanique", "fiche", "Chute libre et second principe",
     "Le vecteur vitesse est tangent à la trajectoire. La variation de vitesse donne l'accélération.\n"
     "Second principe (théorème du centre d'inertie) : somme des forces = m × a.\n"
     "Chute libre : seule la gravité agit, a = g = 9,8 m/s² ; v = g × t ; distance = ½ × g × t².",
     None),
    ("2nde", "Mécanique", "exercise", "Chute libre",
     "Une pierre tombe sans vitesse initiale. Calculer sa vitesse après 2 s et la distance parcourue (g = 9,8 m/s²).",
     "v = g × t = 9,8 × 2 = 19,6 m/s.\n"
     "d = ½ × g × t² = 0,5 × 9,8 × 4 = 19,6 m."),
    ("2nde", "Chimie", "fiche", "Quantité de matière et mole",
     "La mole compte les entités : n = N / Na, avec Na = 6,02 × 10²³ /mol.\n"
     "Masse molaire M (g/mol) : somme des masses molaires des atomes (H : 1 ; C : 12 ; O : 16).\n"
     "n = m / M ; concentration molaire : C = n / V (mol/L).",
     None),
    ("2nde", "Chimie", "exercise", "Quantité de matière",
     "Calculer la quantité de matière contenue dans 18 g d'eau (M_eau = 18 g/mol), puis le nombre de molécules.",
     "n = m / M = 18 / 18 = 1 mol.\n"
     "N = n × Na = 1 × 6,02 × 10²³ = 6,02 × 10²³ molécules."),
    ("1ere", "Physique nucléaire", "fiche", "Radioactivité et décroissance",
     "Loi de décroissance : N(t) = N0 × exp(-λ t) ; temps de demi-vie t½ = ln(2) / λ.\n"
     "Activité A = λ × N (béquerrels). L'énergie de liaison : E = Δm × c².\n"
     "Alpha (noyau d'hélium), bêta (électron), gamma (rayonnement).",
     None),
    ("1ere", "Physique nucléaire", "exercise", "Temps de demi-vie",
     "Un échantillon a une activité de 800 Bq. Son temps de demi-vie est de 10 jours. Quelle activité au bout de 30 jours ?",
     "30 jours = 3 demi-vies : A = 800 / 2³ = 800 / 8 = 100 Bq."),
    ("1ere", "Chimie organique", "fiche", "Alcanes et alcools",
     "Alcanes : CnH2n+2, chaîne saturée (méthane, éthane, propane...).\n"
     "Alcools : groupe hydroxyle -OH (méthanol CH3OH, éthanol C2H5OH).\n"
     "Combustion complète d'un alcane : CO2 + H2O.",
     None),
    ("1ere", "Chimie organique", "exercise", "Combustion du propane",
     "Écrire l'équation de la combustion complète du propane C3H8.",
     "C3H8 + 5 O2 → 3 CO2 + 4 H2O\n"
     "(équilibre : 3 C, 8 H, 10 O de chaque côté)."),
    ("tle", "Mécanique quantique", "fiche", "Photons et effet photoélectrique",
     "Énergie d'un photon : E = h × ν, avec h = 6,63 × 10⁻³⁴ J·s ; λν = c.\n"
     "Effet photoélectrique : un photon arrache un électron si E ≥ W_extraction.\n"
     "E (eV) = 1240 / λ (nm).",
     None),
    ("tle", "Mécanique quantique", "exercise", "Énergie d'un photon",
     "Calculer l'énergie d'un photon vert de longueur d'onde 550 nm, en joules puis en eV.",
     "ν = c / λ = 3,00 × 10⁸ / 550 × 10⁻⁹ = 5,45 × 10¹⁴ Hz.\n"
     "E = h × ν = 6,63 × 10⁻³⁴ × 5,45 × 10¹⁴ = 3,6 × 10⁻¹⁹ J.\n"
     "En eV : 1240 / 550 ≈ 2,3 eV."),
    ("tle", "Chimie", "fiche", "Avancement et équilibre",
     "Tableau d'avancement : réactifs, produits, avancement x. Réaction totale : x_max quand le réactif limitant est épuisé.\n"
     "Taux d'avancement final : τ = x_f / x_max. Équilibre : τ < 1.\n"
     "Constante d'acidité : pH = -log[H3O+] ; produit ionique de l'eau Ke = [H3O+][OH-] = 10⁻¹⁴.",
     None),
    ("tle", "Chimie", "exercise", "Réactif limitant et avancement",
     "On mélange 0,10 mol de HCl et 0,05 mol de Zn : Zn + 2 HCl → Zn²⁺ + H2. Trouver le réactif limitant et x_max.",
     "Pour 0,05 mol de Zn il faut 0,10 mol de HCl : les deux sont limitants en même temps (proportions stœchiométriques).\n"
     "x_max = 0,05 mol : tout le zinc et tout l'acide sont consommés, il se forme 0,05 mol de H2."),
]


def rows() -> list[PCContent]:
    return [PCContent(level=level, chapter=chapter, kind=kind, title=title, body=body, answer=answer)
            for level, chapter, kind, title, body, answer in SEED]
