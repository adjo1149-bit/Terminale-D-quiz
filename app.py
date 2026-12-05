import streamlit as st
st.set_page_config(page_title="Terminale D - Réussite")

if "compte" not in st.session_state:
    st.session_state.compte = None
if "comptes_crees" not in st.session_state:
    st.session_state.comptes_crees = {}  # On garde les comptes en mémoire : pseudo -> infos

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
                    st.warning("Ce pseudo existe déjà, choisis un autre pseudo")
                else:
                    st.session_state.comptes_crees[pseudo] = {"nom": nom, "prenom": prenom, "classe": classe, "pseudo": pseudo, "mdp": mdp}
                    st.session_state.compte = st.session_state.comptes_crees[pseudo]
                    st.rerun()
            else:
                st.warning("Remplis tout : Nom, Prénom, Pseudo, Mot de passe")

    else:
        st.subheader("Connexion rapide")
        st.write("Tu as déjà un compte ? Mets juste ton Pseudo + Mot de passe.")
        pseudo2 = st.text_input("Ton Pseudo")
        mdp2 = st.text_input("Ton Mot de passe", type="password")
        if st.button("Entrer dans mon compte"):
            if pseudo2 in st.session_state.comptes_crees and st.session_state.comptes_crees[pseudo2]["mdp"] == mdp2:
                st.session_state.compte = st.session_state.comptes_crees[pseudo2]
                st.rerun()
            else:
                st.error("Pseudo ou mot de passe faux. Vérifie ou crée un compte.")

    st.write("⚠️ À faire vérifier par ton prof, c'est lui qui a raison")

else:
    c = st.session_state.compte
    st.title(f"Salut {c['prenom']} ! 👋")
    st.write(f"Pseudo : **{c['pseudo']}** | Classe : **{c['classe']}**")
    if st.button("Se déconnecter"):
        st.session_state.compte = None
        st.rerun()
    st.write("---")
    st.write("Ici on mettra tes quiz - Maths 1 et Maths 2 ont déjà 10 questions")
    st.write("Teste d'abord la connexion, puis on remet les quiz complets.")
