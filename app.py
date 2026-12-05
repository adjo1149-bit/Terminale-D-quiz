import streamlit as st
st.set_page_config(page_title="Terminale D - Réussite")

if "compte" not in st.session_state:
    st.session_state.compte = None
if "comptes_crees" not in st.session_state:
    st.session_state.comptes_crees = {}
if "classement" not in st.session_state:
    st.session_state.classement = []  # liste des scores

# --- PAGE D'ACCUEIL ---
if st.session_state.compte is None:
    st.title("🎓 Terminale D - Réussite")
    st.write("Apprendre + Jouer + Progresser")
    st.write("---")
    choix = st.radio("Tu as déjà un compte ?", ["Non, je crée mon compte", "Oui, j'ai déjà un compte"])

    if choix == "Non, je crée mon compte":
        st.subheader("Créer mon compte")
        nom = st.text_input("Nom")
        prenom = st.text_input("Prénom")
        classe = st.selectbox("Classe", ["Terminale D", "Terminale C", "Terminale A"])
        pseudo = st.text_input("Pseudo")
        mdp = st.text_input("Mot de passe", type="password")
        if st.button("Créer mon compte et commencer"):
            if nom and prenom and pseudo and mdp:
                if pseudo in st.session_state.comptes_crees:
                    st.warning("Ce pseudo existe déjà, choisis un autre")
                else:
                    st.session_state.comptes_crees[pseudo] = {"nom": nom, "prenom": prenom, "classe": classe, "pseudo": pseudo, "mdp": mdp}
                    st.session_state.compte = st.session_state.comptes_crees[pseudo]
                    st.rerun()
            else:
                st.warning("Remplis tout")
    else:
        st.subheader("Connexion rapide")
        pseudo2 = st.text_input("Ton Pseudo")
        mdp2 = st.text_input("Ton Mot de passe", type="password")
        if st.button("Entrer dans mon compte"):
            if pseudo2 in st.session_state.comptes_crees and st.session_state.comptes_crees[pseudo2]["mdp"] == mdp2:
                st.session_state.compte = st.session_state.comptes_crees[pseudo2]
                st.rerun()
            else:
                st.error("Pseudo ou mot de passe faux")
    st.write("⚠️ À faire vérifier par ton prof, c'est lui qui a raison")

else:
    c = st.session_state.compte
    st.title(f"Salut {c['prenom']} ! 👋")
    st.write(f"Pseudo : **{c['pseudo']}** | Classe : **{c['classe']}**")
    if st.button("Se déconnecter"):
        st.session_state.compte = None
        st.rerun()
    st.write("---")

    # Menu
    menu = st.selectbox("Que veux-tu faire ?", ["Faire un Quiz", "Voir le Classement"])

    if menu == "Voir le Classement":
        st.subheader("🏆 Classement de la classe")
        if len(st.session_state.classement) == 0:
            st.write("Pas encore de score. Fais un quiz !")
        else:
            # On trie du plus grand au plus petit
            tri = sorted(st.session_state.classement, key=lambda x: x["score"], reverse=True)
            for i, s in enumerate(tri):
                st.write(f"{i+1}. **{s['pseudo']}** - {s['chapitre']} : {s['score']}/10")

    else:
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
            ("Si f'(x) = 0 et f''(x) > 0, on a un :", ["Maximum", "Minimum", "Point d'inflexion", "Rien"], "Minimum"),
            ("Une asymptote verticale a pour équation :", ["x = a", "y = a", "y = ax + b", "y = 0"], "x = a"),
            ("Une asymptote horizontale a pour équation :", ["x = a", "y = l", "y = ax + b", "x = 0"], "y = l"),
            ("La courbe de f et celle de f' : f' donne :", ["Les variations de f", "La valeur de f", "L'aire", "Le volume"], "Les variations de f"),
            ("Pour étudier f, on commence par :", ["Son ensemble de définition", "Sa dérivée seconde", "Son graphe", "Son inverse"], "Son ensemble de définition"),
            ("Si lim f(x) = +infini quand x -> a, la droite x = a est :", ["Asymptote verticale", "Asymptote horizontale", "Tangente", "Sécante"], "Asymptote verticale"),
            ("Le tableau de variation résume :", ["Les limites et les variations", "Les couleurs", "Les valeurs de x", "Les unités"], "Les limites et les variations"),
        ],
        }

        chapitre = st.selectbox("Chapitre :", list(QUIZ.keys()))
        questions = QUIZ[chapitre]
        st.subheader(chapitre)
        st.write(f"{len(questions)} questions")
        score = 0
        for i, (q, choix, bonne) in enumerate(questions):
            rep = st.radio(f"Q{i+1} : {q}", choix, key=f"{chapitre}_{i}")
            if rep == bonne:
                score += 1
        if st.button("Voir mon score et l'enregistrer"):
            st.success(f"{c['pseudo']}, ton score : {score} / {len(questions)}")
            # On enregistre dans le classement
            st.session_state.classement.append({"pseudo": c['pseudo'], "chapitre": chapitre, "score": score})
            if score == len(questions):
                st.balloons()
            st.write("Va voir dans le menu -> Voir le Classement")
