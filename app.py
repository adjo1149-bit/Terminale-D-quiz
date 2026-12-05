import streamlit as st
import json
import os
st.set_page_config(page_title="Terminale D - Réussite", layout="wide")

# --- Fonctions pour sauvegarder dans un fichier ---
def charger(nom_fichier):
    if os.path.exists(nom_fichier):
        with open(nom_fichier, "r") as f:
            return json.load(f)
    return {}

def sauvegarder(nom_fichier, data):
    with open(nom_fichier, "w") as f:
        json.dump(data, f)

# On charge les comptes depuis le fichier, pas depuis la mémoire vide
if "compte" not in st.session_state:
    st.session_state.compte = None
if "comptes_crees" not in st.session_state:
    st.session_state.comptes_crees = charger("comptes.json")
if "classement" not in st.session_state:
    # classement est une liste, on gère à part
    if os.path.exists("classement.json"):
        with open("classement.json", "r") as f:
            st.session_state.classement = json.load(f)
    else:
        st.session_state.classement = []
if "page" not in st.session_state:
    st.session_state.page = "Quiz"

# --- PAGE CONNEXION ---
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
                    st.warning("Ce pseudo existe déjà, connecte-toi")
                else:
                    nouveau = {"nom": nom, "prenom": prenom, "classe": classe, "pseudo": pseudo, "mdp": mdp}
                    st.session_state.comptes_crees[pseudo] = nouveau
                    sauvegarder("comptes.json", st.session_state.comptes_crees)  # <-- ON SAUVEGARDE DANS LE FICHIER
                    st.session_state.compte = nouveau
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
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        if st.button("🏠 Accueil"):
            st.session_state.page = "Accueil"; st.rerun()
    with col2:
        if st.button("📝 Quiz"):
            st.session_state.page = "Quiz"; st.rerun()
    with col3:
        if st.button("🏆 Classement"):
            st.session_state.page = "Classement"; st.rerun()
    with col4:
        if st.button("🚪 Déconnexion"):
            st.session_state.compte = None; st.rerun()
    st.write("---")
    st.write(f"Connecté : **{c['pseudo']}** | Classe : **{c['classe']}**")

    if st.session_state.page == "Accueil":
        st.title(f"Salut {c['prenom']} ! 👋")
        st.write("Bienvenue sur **Terminale D - Réussite**")
        st.write("Maintenant ton compte est sauvegardé, même si on met à jour le site !")
        st.write("Maths 1, 2, 3 : 10 questions chacun ✅")

    elif st.session_state.page == "Classement":
        st.title("🏆 Classement")
        if len(st.session_state.classement) == 0:
            st.write("Pas encore de score.")
        else:
            tri = sorted(st.session_state.classement, key=lambda x: x["score"], reverse=True)
            for i, s in enumerate(tri):
                st.write(f"{i+1}. **{s['pseudo']}** - {s['chapitre']} : {s['score']}/10")

    else:
        # --- ICI ON REMETTRA TES QUIZ Maths 1, 2, 3 ---
        # Pour tester la sauvegarde, on met un petit quiz test
        st.title("📝 Quiz")
        st.write("Teste d'abord la connexion : déconnecte-toi, reconnecte-toi, ton compte doit rester.")
        st.write("Si ça marche, on remet Maths 1, 2, 3 + Maths 4.")
        if st.button("Faire un score test 10/10"):
            st.session_state.classement.append({"pseudo": c['pseudo'], "chapitre": "Test", "score": 10})
            with open("classement.json", "w") as f:
                json.dump(st.session_state.classement, f)
            st.success("Score enregistré dans le fichier ! Va voir Classement.")
