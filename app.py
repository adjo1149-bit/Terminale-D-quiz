import streamlit as st

st.title("Terminale D - Réussite")
st.write("39 chapitres - Programme Terminale D - Questions basées sur le programme officiel")
st.write("⚠️ À faire vérifier par ton prof, c'est lui qui a raison en cas de différence.")

# Dictionnaire : Chapitre -> (Question, [Choix], Bonne réponse, Explication)
QUIZ = {
# MATHS
"Maths 1 - Limites, Continuité, Suites, Dérivation": ("Si f est dérivable en a, alors f est :",
    ["Continue en a", "Discontinue en a", "Constante", "Non définie"], "Continue en a", "Dérivable => Continue. La réciproque est fausse."),
"Maths 2 - Étude de fonctions": ("Si f'(x) > 0 sur un intervalle, alors f est :",
    ["Décroissante", "Croissante", "Constante", "Périodique"], "Croissante", "Dérivée positive => fonction croissante."),
"Maths 3 - Nombres complexes": ("Que vaut i² ?",
    ["1", "-1", "0", "i"], "-1", "Par définition, i² = -1."),
"Maths 4 - Log, Exp, Puissance": ("Que vaut ln(e) ?",
    ["0", "1", "e", "10"], "1", "ln(e) = 1 car e^1 = e."),
"Maths 5 - Similitudes directes": ("Une similitude directe :",
    ["Conserve les angles orientés", "Inverse les angles", "Change les angles", "Supprime les angles"], "Conserve les angles orientés", "Elle conserve les angles et les rapports de distances."),
"Maths 6 - Probabilité": ("La probabilité d'un événement certain vaut :",
    ["0", "0.5", "1", "2"], "1", "Événement certain = 1, impossible = 0."),
"Maths 7 - Primitive, Calcul intégral": ("Une primitive de 2x est :",
    ["x²", "x", "2", "x² + 1 seulement"], "x²", "Dérivée de x² = 2x. On peut ajouter une constante."),
"Maths 8 - Équations différentielles": ("La solution de y' = 2y est de la forme :",
    ["C.e^(2x)", "C.x²", "2x + C", "ln(x)"], "C.e^(2x)", "y' = a.y => y = C.e^(a.x)."),
"Maths 9 - Géométrie analytique de l'espace": ("Dans l'espace, un plan est défini par :",
    ["1 point", "1 point et 1 vecteur normal", "2 points seulement", "1 droite seulement"], "1 point et 1 vecteur normal", "Un point + un vecteur normal définissent un plan."),
"Maths 10 - Théorie des graphes": ("Dans un graphe, le degré d'un sommet est :",
    ["Le nombre d'arêtes qui partent de lui", "Le nombre de sommets", "Le nombre de graphes", "Toujours 2"], "Le nombre d'arêtes qui partent de lui", "Degré = nombre d'arêtes incidentes au sommet."),

# SVT
"SVT 1 - Matériel génétique": ("Quel est le support de l'information génétique ?",
    ["La protéine", "L'ADN", "Le glucose", "L'ATP"], "L'ADN", "L'ADN porte les gènes."),
"SVT 2 - Hérédité humaine": ("Un gène est :",
    ["Toute la cellule", "Une portion d'ADN qui code un caractère", "Un chromosome entier", "Un gamète"], "Une portion d'ADN qui code un caractère", "Un gène = portion d'ADN."),
"SVT 3 - Gamétogenèse et cycles sexuels": ("Un gamète humain est :",
    ["Diploïde 2n", "Haploïde n", "Tétraploïde 4n", "Triploïde 3n"], "Haploïde n", "Gamète = n chromosomes."),
"SVT 4 - Fécondation et 1ères étapes": ("La fécondation donne :",
    ["Un gamète", "Un zygote 2n", "Une cellule n", "Un ovule"], "Un zygote 2n", "n + n = 2n."),
"SVT 5 - Reproduction chez les Spermaphytes": ("Chez les Spermaphytes, la reproduction sexuée se fait par :",
    ["Des spores", "Des fleurs / graines", "Des bourgeons", "Des racines seulement"], "Des fleurs / graines", "Spermaphytes = plantes à graines."),
"SVT 6 - Tissu nerveux": ("Le neurone transmet :",
    ["Un message nerveux", "Du sang", "De l'urine", "De l'air"], "Un message nerveux", "Le neurone conduit l'influx nerveux."),
"SVT 7 - Muscle strié squelettique": ("La contraction du muscle consomme :",
    ["Du glucose seulement", "De l'ATP", "De l'eau seulement", "Du fer"], "De l'ATP", "ATP = énergie de la contraction."),
"SVT 8 - Immunologie": ("Le soi, c'est :",
    ["Ce qui est étranger", "Ce qui appartient à l'organisme", "Un virus", "Une bactérie"], "Ce qui appartient à l'organisme", "Le système immunitaire distingue soi / non-soi."),
"SVT 9 - Régulation du milieu intérieur": ("La glycémie, c'est le taux de :",
    ["Sel dans le sang", "Glucose dans le sang", "Fer dans le sang", "Eau dans le sang"], "Glucose dans le sang", "Glycémie = taux de glucose."),
"SVT 10 - Activité cardiaque et pression artérielle": ("Le coeur est :",
    ["Un muscle qui pompe le sang", "Un os", "Un nerf", "Un poumon"], "Un muscle qui pompe le sang", "Le coeur propulse le sang dans les vaisseaux."),

# PHYSIQUE-CHIMIE
"Physique 1 - Cinématique du point": ("La cinématique étudie :",
    ["Les causes du mouvement", "Le mouvement sans les causes", "Les forces", "L'énergie"], "Le mouvement sans les causes", "Cinématique = description du mouvement."),
"Physique 2 - Mouvement du centre d'inertie": ("Dans un référentiel galiléen, ΣF = :",
    ["m.aG", "0 toujours", "m.v", "m.g²"], "m.aG", "Théorème du centre d'inertie."),
"Physique 3 - Gravitation": ("La force de gravitation entre 2 masses dépend de :",
    ["Leur couleur", "Le produit des masses / distance²", "Leur température", "Leur vitesse"], "Le produit des masses / distance²", "Loi de Newton : F = G.m1.m2 / d²."),
"Physique 4 - Projectile et particule chargée en champ E": ("Un projectile en chute libre sans frottement a pour accélération :",
    ["0", "g", "2g", "Sa vitesse"], "g", "En chute libre, a = g."),
"Physique 5 - Oscillations mécaniques": ("Un oscillateur harmonique a une période qui dépend de :",
    ["L'amplitude", "La masse et la raideur", "La couleur", "La température seulement"], "La masse et la raideur", "T = 2π.√(m/k) pour masse-ressort."),
"Physique 6 - Champ magnétique": ("L'unité du champ magnétique B est :",
    ["Le Volt", "Le Tesla", "L'Ampère", "Le Joule"], "Le Tesla", "B en Tesla (T)."),
"Physique 7 - Particule chargée dans B uniforme": ("Une particule chargée dans B uniforme, avec v perpendiculaire à B, a un mouvement :",
    ["Rectiligne", "Circulaire uniforme", "Parabolique", "Immobilie"], "Circulaire uniforme", "Force de Lorentz => mouvement circulaire uniforme."),
"Physique 8 - Auto-induction": ("La tension aux bornes d'une bobine est :",
    ["u = L.di/dt", "u = R.i²", "u = C.i", "u = 0"], "u = L.di/dt", "Bobine : u = L.di/dt + r.i."),
"Physique 9 - Circuit RLC en régime sinusoïdal forcé": ("À la résonance, la pulsation est :",
    ["ω0 = 1/√(LC)", "ω0 = LC", "ω0 = R.C", "ω0 = 0"], "ω0 = 1/√(LC)", "Résonance RLC : ω0 = 1/√(LC)."),
"Physique 10 - Niveau d'énergie atomique": ("Quand un atome passe d'un niveau haut à un niveau bas, il :",
    ["Absorbe un photon", "Émet un photon", "Ne fait rien", "Disparaît"], "Émet un photon", "Émission = perte d'énergie sous forme de photon."),
"Physique 11 - Noyau atomique et réaction nucléaire": ("La relation d'Einstein est :",
    ["E = m.c²", "E = m.v", "E = m.g", "E = m.c"], "E = m.c²", "E = m.c²."),
"Chimie 1 - Alcools": ("Le groupe caractéristique d'un alcool est :",
    ["-COOH", "-NH2", "-OH", "-CHO"], "-OH", "Alcool = groupe hydroxyle -OH."),
"Chimie 2 - Amines": ("Une amine contient :",
    ["Un atome d'azote lié à du carbone", "Un atome de fer", "Un atome de soufre", "Un atome de chlore"], "Un atome d'azote lié à du carbone", "Amine = N lié à C."),
"Chimie 3 - Acide carboxylique et dérivés": ("Le groupe d'un acide carboxylique est :",
    ["-OH", "-COOH", "-NH2", "-CHO"], "-COOH", "Acide carboxylique = -COOH."),
"Chimie 4 - Acides aminés": ("Un acide aminé possède :",
    ["-COOH et -NH2", "-OH et -Cl", "-CHO et -OH", "-COOH seulement"], "-COOH et -NH2", "Acide aminé = bifonctionnel : acide + amine."),
"Chimie 5 - Solution d'HCl et NaOH": ("HCl est un :",
    ["Acide fort", "Acide faible", "Base forte", "Base faible"], "Acide fort", "HCl se dissocie totalement dans l'eau."),
"Chimie 6 - Notion de couple acide-base": ("Selon Brönsted, un acide :",
    ["Capte H+", "Cède H+", "Capte un électron", "Cède un électron"], "Cède H+", "Acide = donneur de proton H+."),
"Chimie 7 - Réaction acide-base": ("Une réaction acide-base est un transfert de :",
    ["Proton H+", "Électron", "Neutron", "Photon"], "Proton H+", "Acide-base = transfert de proton."),
"Chimie 8 - Cinétique chimique": ("Si on augmente la concentration, la vitesse de réaction en général :",
    ["Diminue", "Augmente", "Ne change pas", "Devient nulle"], "Augmente", "Plus de réactifs => plus de chocs => plus vite."),
}

matiere = st.selectbox("Choisis la matière :", ["Maths", "SVT", "Physique-Chimie"])
if matiere == "Maths":
    liste = [k for k in QUIZ if k.startswith("Maths")]
elif matiere == "SVT":
    liste = [k for k in QUIZ if k.startswith("SVT")]
else:
    liste = [k for k in QUIZ if k.startswith("Physique") or k.startswith("Chimie")]

chapitre = st.selectbox("Choisis le chapitre :", liste)
question, choix, bonne, explication = QUIZ[chapitre]

st.subheader(chapitre)
reponse = st.radio(question, choix)
if st.button("Valider"):
    if reponse == bonne:
        st.success(f"Bravo ! ✅ {explication}")
    else:
        st.error(f"Raté ❌ La bonne réponse était : {bonne}. {explication}")
