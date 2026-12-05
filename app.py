import streamlit as st

st.set_page_config(page_title="Terminale D - Réussite")

if "compte" not in st.session_state:
    st.session_state.compte = None

# --- PAGE D'ACCUEIL + COMPTE ---
if st.session_state.compte is None:
    st.title("🎓 Terminale D - Réussite")
    st.write("Apprendre + Jouer + Progresser")
    st.write("---")
    st.subheader("1. Crée ton compte élève")

    nom = st.text_input("Nom")
    prenom = st.text_input("Prénom")
    classe = st.selectbox("Classe", ["Terminale D", "Terminale C", "Terminale A"])
    pseudo = st.text_input("Pseudo")
    mdp = st.text_input("Mot de passe", type="password")

    if st.button("Créer mon compte et commencer"):
        if nom and prenom and pseudo and mdp:
            st.session_state.compte = {"nom": nom, "prenom": prenom, "classe": classe, "pseudo": pseudo}
            st.rerun()
        else:
            st.warning("Remplis tout : Nom, Prénom, Pseudo, Mot de passe")
    st.write("⚠️ À faire vérifier par ton prof, c'est lui qui a raison")

else:
    c = st.session_state.compte
    st.title(f"Salut {c['prenom']} ! 👋")
    st.write(f"Pseudo : **{c['pseudo']}** | Classe : **{c['classe']}**")
    if st.button("Se déconnecter"):
        st.session_state.compte = None
        st.rerun()
    st.write("---")

    QUIZ = {
    "Maths 1 - Limites, Continuité, Suites, Dérivation": [
        ("Si f est dérivable en a, alors f est :", ["Continue en a", "Discontinue en a", "Constante", "Non définie"], "Continue en a"),
        ("lim (1/x) quand x -> +infini vaut :", ["0", "1", "+infini", "-infini"], "0"),
        ("Une suite arithmétique de raison r : chaque terme =", ["Précédent + r", "Précédent x r", "Précédent - r", "Précédent / r"], "Précédent + r"),
        ("Une suite géométrique de raison q : chaque terme =", ["Précédent + q", "Précédent x q", "Précédent - q", "Précédent / q"], "Précédent x q"),
        ("Si lim f(x) = f(a) quand x -> a, alors f est :", ["Continue en a", "Dérivable en a", "Périodique", "Constante"], "Continue en a"),
        ("La dérivée de x² est :", ["2x", "x", "x²", "2"], "2x"),
        ("La dérivée de 1/x est :", ["-1/x²", "1/x²", "ln(x)", "x"], "-1/x²"),
        ("Si f'(x) > 0, alors f est :", ["Croissante", "Décroissante", "Constante", "Périodique"], "Croissante"),
        ("Le théorème des valeurs intermédiaires sert à :", ["Montrer l'existence d'une solution de f(x)=m", "Calculer une dérivée", "Trouver une limite", "Dessiner une courbe"], "Montrer l'existence d'une solution de f(x)=m"),
        ("Une fonction continue sur [a,b] et strictement monotone est :", ["Une bijection", "Une constante", "Périodique", "Discontinue"], "Une bijection"),
    ],
    "Maths 2 - Étude de fonctions": [
        ("Si f'(x) > 0 sur un intervalle, f est :", ["Croissante", "Décroissante", "Constante", "Périodique"], "Croissante"),
        ("Si f'(x) < 0 sur un intervalle, f est :", ["Croissante", "Décroissante", "Constante", "Périodique"], "Décroissante"),
        ("Un point où f' s'annule en changeant de signe est :", ["Un extremum", "Une asymptote", "Un point de discontinuité", "Un zéro"], "Un extremum"),
        ("Si f'(x) = 0 et f'' (x) > 0, on a un :", ["Maximum", "Minimum", "Point d'inflexion", "Rien"], "Minimum"),
        ("Une asymptote verticale a pour équation :", ["x = a", "y = a", "y = ax + b", "y = 0"], "x = a"),
        ("Une asymptote horizontale a pour équation :", ["x = a", "y = l", "y = ax + b", "x = 0"], "y = l"),
        ("La courbe de f et celle de f' : f' donne :", ["Les variations de f", "La valeur de f", "L'aire", "Le volume"], "Les variations de f"),
        ("Pour étudier f, on commence par :", ["Son ensemble de définition", "Sa dérivée seconde", "Son graphe", "Son inverse"], "Son ensemble de définition"),
        ("Si lim f(x) = +infini quand x -> a, la droite x = a est :", ["Asymptote verticale", "Asymptote horizontale", "Tangente", "Sécante"], "Asymptote verticale"),
        ("Le tableau de variation résume :", ["Les limites et les variations", "Les couleurs", "Les valeurs de x", "Les unités"], "Les limites et les variations"),
    ],
    "Maths 3 - Nombres complexes": [("Que vaut i² ?", ["1", "-1", "0", "i"], "-1")],
    "Maths 4 - Log, Exp, Puissance": [("Que vaut ln(e) ?", ["0", "1", "e", "10"], "1")],
    "Maths 5 - Similitudes directes": [("Une similitude directe :", ["Conserve les angles orientés", "Inverse les angles", "Change les angles", "Supprime les angles"], "Conserve les angles orientés")],
    "Maths 6 - Probabilité": [("Probabilité d'un événement certain :", ["0", "0.5", "1", "2"], "1")],
    "Maths 7 - Primitive, Calcul intégral": [("Une primitive de 2x est :", ["x²", "x", "2", "x²+1 seulement"], "x²")],
    "Maths 8 - Équations différentielles": [("Solution de y'=2y :", ["C.e^(2x)", "C.x²", "2x+C", "ln(x)"], "C.e^(2x)")],
    "Maths 9 - Géométrie analytique de l'espace": [("Un plan est défini par :", ["1 point", "1 point et 1 vecteur normal", "2 points", "1 droite"], "1 point et 1 vecteur normal")],
    "Maths 10 - Théorie des graphes": [("Le degré d'un sommet est :", ["Nombre d'arêtes qui partent de lui", "Nombre de sommets", "Nombre de graphes", "Toujours 2"], "Nombre d'arêtes qui partent de lui")],
    "SVT 1 - Matériel génétique": [("Support de l'information génétique ?", ["Protéine", "ADN", "Glucose", "ATP"], "ADN")],
    "SVT 2 - Hérédité humaine": [("Un gène est :", ["Toute la cellule", "Une portion d'ADN", "Un chromosome entier", "Un gamète"], "Une portion d'ADN")],
    "SVT 3 - Gamétogenèse et cycles sexuels": [("Un gamète humain est :", ["Diploïde 2n", "Haploïde n", "4n", "3n"], "Haploïde n")],
    "SVT 4 - Fécondation": [("La fécondation donne :", ["Un gamète", "Un zygote 2n", "Une cellule n", "Un ovule"], "Un zygote 2n")],
    "SVT 5 - Spermaphytes": [("Reproduction des Spermaphytes par :", ["Spores", "Fleurs / graines", "Bourgeons", "Racines"], "Fleurs / graines")],
    "SVT 6 - Tissu nerveux": [("Le neurone transmet :", ["Un message nerveux", "Du sang", "De l'urine", "De l'air"], "Un message nerveux")],
    "SVT 7 - Muscle strié squelettique": [("La contraction consomme :", ["Glucose seulement", "ATP", "Eau", "Fer"], "ATP")],
    "SVT 8 - Immunologie": [("Le soi, c'est :", ["Étranger", "Ce qui appartient à l'organisme", "Un virus", "Une bactérie"], "Ce qui appartient à l'organisme")],
    "SVT 9 - Régulation milieu intérieur": [("La glycémie, c'est le taux de :", ["Sel", "Glucose", "Fer", "Eau"], "Glucose")],
    "SVT 10 - Activité cardiaque": [("Le coeur est :", ["Un muscle qui pompe le sang", "Un os", "Un nerf", "Un poumon"], "Un muscle qui pompe le sang")],
    "Physique 1 - Cinématique": [("La cinématique étudie :", ["Les causes", "Le mouvement sans les causes", "Les forces", "L'énergie"], "Le mouvement sans les causes")],
    "Physique 2 - Centre d'inertie": [("ΣF =", ["m.aG", "0 toujours", "m.v", "m.g²"], "m.aG")],
    "Physique 3 - Gravitation": [("Force de gravitation dépend de :", ["Couleur", "Produit des masses / distance²", "Température", "Vitesse"], "Produit des masses / distance²")],
    "Physique 4 - Projectile": [("En chute libre, a =", ["0", "g", "2g", "Vitesse"], "g")],
    "Physique 5 - Oscillations mécaniques": [("Période dépend de :", ["Amplitude", "Masse et raideur", "Couleur", "Température"], "Masse et raideur")],
    "Physique 6 - Champ magnétique": [("Unité de B :", ["Volt", "Tesla", "Ampère", "Joule"], "Tesla")],
    "Physique 7 - Particule dans B": [("v perpendiculaire à B => mouvement :", ["Rectiligne", "Circulaire uniforme", "Parabolique", "Immobile"], "Circulaire uniforme")],
    "Physique 8 - Auto-induction": [("Tension bobine :", ["u = L.di/dt", "u = R.i²", "u = C.i", "u = 0"], "u = L.di/dt")],
    "Physique 9 - Circuit RLC": [("À la résonance ω0 =", ["1/√(LC)", "LC", "R.C", "0"], "1/√(LC)")],
    "Physique 10 - Niveau d'énergie": [("Atome niveau haut -> bas :", ["Absorbe photon", "Émet photon", "Rien", "Disparaît"], "Émet photon")],
    "Physique 11 - Noyau atomique": [("Relation Einstein :", ["E=m.c²", "E=m.v", "E=m.g", "E=m.c"], "E=m.c²")],
    "Chimie 1 - Alcools": [("Groupe alcool :", ["-COOH", "-NH2", "-OH", "-CHO"], "-OH")],
    "Chimie 2 - Amines": [("Amine contient :", ["Azote lié à carbone", "Fer", "Soufre", "Chlore"], "Azote lié à carbone")],
    "Chimie 3 - Acide carboxylique": [("Groupe acide carboxylique :", ["-OH", "-COOH", "-NH2", "-CHO"], "-COOH")],
    "Chimie 4 - Acides aminés": [("Acide aminé possède :", ["-COOH et -NH2", "-OH et -Cl", "-CHO et -OH", "-COOH seulement"], "-COOH et -NH2")],
    "Chimie 5 - HCl et NaOH": [("HCl est :", ["Acide fort", "Acide faible", "Base forte", "Base faible"], "Acide fort")],
    "Chimie 6 - Couple acide-base": [("Acide Brönsted :", ["Capte H+", "Cède H+", "Capte électron", "Cède électron"], "Cède H+")],
    "Chimie 7 - Réaction acide-base": [("Transfert de :", ["Proton H+", "Électron", "Neutron", "Photon"], "Proton H+")],
    "Chimie 8 - Cinétique chimique": [("Si concentration augmente, vitesse :", ["Diminue", "Augmente", "Ne change pas", "Devient nulle"], "Augmente")],
    }

    matiere = st.selectbox("Matière :", ["Maths", "SVT", "Physique-Chimie"])
    if matiere == "Maths":
        liste = [k for k in QUIZ if k.startswith("Maths")]
    elif matiere == "SVT":
        liste = [k for k in QUIZ if k.startswith("SVT")]
    else:
        liste = [k for k in QUIZ if k.startswith("Physique") or k.startswith("Chimie")]

    chapitre = st.selectbox("Chapitre :", liste)
    questions = QUIZ[chapitre]
    st.subheader(chapitre)
    st.write(f"{len(questions)} questions")

    score = 0
    for i, (q, choix, bonne) in enumerate(questions):
        rep = st.radio(f"Q{i+1} : {q}", choix, key=f"{chapitre}_{i}")
        if rep == bonne:
            score += 1

    if st.button("Voir mon score"):
        st.success(f"{c['pseudo']}, ton score : {score} / {len(questions)}")
        if score == len(questions):
            st.balloons()
