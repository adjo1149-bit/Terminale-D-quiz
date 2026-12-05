import streamlit as st
import json
import os
import random
st.set_page_config(page_title="Terminale D - Réussite", layout="wide")

def charger(nom, defaut):
    if os.path.exists(nom):
        with open(nom, "r") as f:
            return json.load(f)
    return defaut

def sauvegarder(nom, data):
    with open(nom, "w") as f:
        json.dump(data, f)

if "compte" not in st.session_state:
    st.session_state.compte = None
if "comptes_crees" not in st.session_state:
    st.session_state.comptes_crees = charger("comptes.json", {})
if "classement" not in st.session_state:
    st.session_state.classement = charger("classement.json", [])
if "page" not in st.session_state:
    st.session_state.page = "Quiz"

# --- FONCTION POUR CALCULER LE CLASSEMENT GENERAL ---
def classement_general():
    totaux = {}
    for s in st.session_state.classement:
        p = s["pseudo"]
        if p not in totaux:
            totaux[p] = {"pseudo": p, "total": 0, "nb_quiz": 0}
        totaux[p]["total"] += s["score"]
        totaux[p]["nb_quiz"] += 1
    for v in totaux.values():
        v["moyenne"] = round(v["total"] / v["nb_quiz"], 1) if v["nb_quiz"] > 0 else 0
    # On classe par total, puis par moyenne
    liste = sorted(totaux.values(), key=lambda x: (x["total"], x["moyenne"]), reverse=True)
    return liste

def mon_rang(pseudo):
    liste = classement_general()
    for i, u in enumerate(liste):
        if u["pseudo"] == pseudo:
            return i+1, u, len(liste)
    return None, None, len(liste)

# --- CONNEXION ---
if st.session_state.compte is None:
    st.title("🎓 Terminale D - Réussite")
    st.write("Apprendre + Jouer + Progresser")
    st.write("---")
    choix = st.radio("Tu as déjà un compte ?", ["Non, je crée mon compte", "Oui, j'ai déjà un compte"])
    if choix == "Non, je crée mon compte":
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
                    sauvegarder("comptes.json", st.session_state.comptes_crees)
                    st.session_state.compte = nouveau
                    st.rerun()
            else:
                st.warning("Remplis tout")
    else:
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
    # MENU EN HAUT
    col1, col2, col3, col4, col5 = st.columns(5)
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
        if st.button("👤 Mon Profil"):
            st.session_state.page = "Profil"; st.rerun()
    with col5:
        if st.button("🚪 Déconnexion"):
            st.session_state.compte = None; st.rerun()
    st.write("---")
    rang, mes_stats, total_joueurs = mon_rang(c['pseudo'])
    if rang:
        st.write(f"Connecté : **{c['pseudo']}** | Classe : **{c['classe']}** | 🏆 Rang général : **{rang}/{total_joueurs}** | Total : **{mes_stats['total']} pts**")
    else:
        st.write(f"Connecté : **{c['pseudo']}** | Classe : **{c['classe']}** | Fais ton 1er quiz pour avoir un rang !")

    if st.session_state.page == "Accueil":
        st.title(f"Salut {c['prenom']} ! 👋")
        st.write("Bienvenue sur **Terminale D - Réussite**")
        st.write("**Maths :** Maths 1 à 5 - 50 questions ✅")
        st.write("**SVT :** SVT 1 à 3 - 30 questions ✅")
        st.write("**Physique-Chimie :** bientôt ⏳")
        if rang:
            st.success(f"Ton rang général : {rang} sur {total_joueurs} | Total : {mes_stats['total']} pts | Moyenne : {mes_stats['moyenne']}/10 | Quiz faits : {mes_stats['nb_quiz']}")

    elif st.session_state.page == "Profil":
        st.title(f"👤 Profil de {c['pseudo']}")
        st.write(f"**Nom :** {c['prenom']} {c['nom']}")
        st.write(f"**Classe :** {c['classe']}")
        st.write(f"**Pseudo :** {c['pseudo']}")
        st.write("---")
        if rang:
            st.subheader("📊 Mes stats générales - Toutes matières confondues")
            st.write(f"🏆 **Rang général : {rang} / {total_joueurs}**")
            st.write(f"⭐ **Total : {mes_stats['total']} points**")
            st.write(f"📈 **Moyenne : {mes_stats['moyenne']} / 10**")
            st.write(f"📝 **Nombre de quiz faits : {mes_stats['nb_quiz']}**")
            st.write("---")
            st.subheader("📜 Mon historique")
            mes_scores = [s for s in st.session_state.classement if s["pseudo"] == c['pseudo']]
            for s in reversed(mes_scores):
                st.write(f"- {s['chapitre']} : **{s['score']}/10**")
        else:
            st.write("Tu n'as pas encore fait de quiz. Va dans Quiz pour avoir ton rang !")

    elif st.session_state.page == "Classement":
        st.title("🏆 Classement Général - Tous les utilisateurs")
        st.write("On additionne tous tes scores, toutes matières confondues. Celui qui a le plus de points est 1er.")
        liste = classement_general()
        if len(liste) == 0:
            st.write("Pas encore de score.")
        else:
            for i, u in enumerate(liste):
                medal = "🥇" if i==0 else "🥈" if i==1 else "🥉" if i==2 else f"{i+1}."
                toi = " ← C'EST TOI" if u["pseudo"] == c['pseudo'] else ""
                st.write(f"{medal} **{u['pseudo']}** - Total : {u['total']} pts | Moyenne : {u['moyenne']}/10 | Quiz : {u['nb_quiz']}{toi}")

    else:
        QUIZ = {
        "Maths 1 - Limites, Continuité, Suites, Dérivation": [
            ("Si f est dérivable en a, alors f est :", ["Continue en a", "Discontinue en a", "Constante", "Non définie"], "Continue en a"),
            ("lim (1/x) quand x -> +infini vaut :", ["0", "1", "+infini", "-infini"], "0"),
            ("Une suite arithmétique de raison r : chaque terme =", ["Précédent + r", "Précédent x r", "Précédent - r", "Précédent / r"], "Précédent + r"),
            ("Une suite géométrique de raison q : chaque terme =", ["Précédent + q", "Précédent x q", "Précédent - q", "Précédent / q"], "Précédent x q"),
            ("Si lim f(x) = f(a) quand x -> a, alors f est :", ["Continue en a", "Dérivable en a", "Périodique", "Constante"], "Continue en a"),
            ("La dérivée de x² est :", ["2x", "x", "
