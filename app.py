import streamlit as st
import json
import os
import random
import time
from datetime import datetime, date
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
if "debut_session" not in st.session_state:
    st.session_state.debut_session = time.time()

# --- FONCTION 3H / 24H ---
def verifier_temps():
    # On garde le temps utilisé par jour
    temps_data = charger("temps.json", {})
    aujourd_hui = str(date.today())
    if aujourd_hui not in temps_data:
        temps_data[aujourd_hui] = 0
    # On ajoute le temps de cette session
    temps_utilise = temps_data[aujourd_hui] + (time.time() - st.session_state.debut_session)
    # 3 heures = 10800 secondes
    if temps_utilise > 10800:
        st.error("⏰ Tu as déjà utilisé 3h aujourd'hui !")
        st.write("Repose-toi, reviens demain pour continuer. C'est bon pour tes yeux et ton cerveau.")
        st.write(f"Temps utilisé aujourd'hui : {int(temps_utilise/3600)}h {int((temps_utilise%3600)/60)}min / 3h")
        st.stop()
    return temps_data, aujourd_hui

# --- FONCTION CLASSEMENT GENERAL ---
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
    st.write("⏰ Limite : 3h par jour pour te reposer")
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
    # On vérifie les 3h dès que tu es connecté
    verifier_temps()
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
        st.write(f"Connecté : **{c['pseudo']}** | Classe : **{c['classe']}** | 🏆 Rang : **{rang}/{total_joueurs}** | Total : **{mes_stats['total']} pts**")
    else:
        st.write(f"Connecté : **{c['pseudo']}** | Classe : **{c['classe']}** | Fais ton 1er quiz pour avoir un rang !")

    if st.session_state.page == "Accueil":
        st.title(f"Salut {c['prenom']} ! 👋")
        st.write("Bienvenue sur **Terminale D - Réussite**")
        st.write("**Maths :** Maths 1 à 5 - 50 questions ✅")
        st.write("**SVT :** SVT 1 à 3 - 30 questions ✅")
        st.write("**Physique-Chimie :** bientôt ⏳")
        st.write("⏰ Tu as droit à 3h par jour sur l'appli.")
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
                    elif st.session_state.page == "Classement":
        st.title("🏆 Classement Général")
        liste = classement_general()
        if len(liste) == 0:
            st.write("Pas encore de score.")
        else:
            for i, u in enumerate(liste):
                st.write(f"{i+1}. {u['pseudo']} - {u['total']} pts")
    elif st.session_state.page == "Quiz":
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
        "Maths 3 - Nombres complexes": [
            ("Que vaut i² ?", ["1", "-1", "0", "i"], "-1"),
            ("La partie réelle de z = 3 + 2i est :", ["3", "2", "2i", "5"], "3"),
            ("La partie imaginaire de z = 3 + 2i est :", ["3", "2", "2i", "5"], "2"),
            ("Le conjugué de 3 + 2i est :", ["3 - 2i", "3 + 2i", "-3 + 2i", "-3 - 2i"], "3 - 2i"),
            ("Le module de z = 3 + 4i est :", ["5", "7", "1", "12"], "5"),
            ("Si z = a + bi, |z|² =", ["a² + b²", "a² - b²", "a + b", "a² x b²"], "a² + b²"),
            ("z x son conjugué =", ["|z|²", "0", "1", "z²"], "|z|²"),
            ("Un nombre imaginaire pur a pour partie réelle :", ["0", "1", "i", "2"], "0"),
            ("Pour résoudre z² + 1 = 0, on trouve :", ["z = i ou z = -i", "z = 1", "z = 0", "Pas de solution"], "z = i ou z = -i"),
            ("La forme trigonométrique de z sert à :", ["Calculer facilement les puissances et produits", "Dessiner un carré", "Trouver une limite", "Résoudre une équation du 1er degré"], "Calculer facilement les puissances et produits"),
        ],
        "Maths 4 - Log, Exp, Puissance": [
            ("Que vaut ln(e) ?", ["0", "1", "e", "10"], "1"),
            ("Que vaut ln(1) ?", ["0", "1", "e", "-1"], "0"),
            ("Que vaut e^0 ?", ["0", "1", "e", "10"], "1"),
            ("ln(a x b) =", ["ln(a) + ln(b)", "ln(a) x ln(b)", "ln(a) - ln(b)", "ln(a) / ln(b)"], "ln(a) + ln(b)"),
            ("ln(a / b) =", ["ln(a) - ln(b)", "ln(a) + ln(b)", "ln(a) x ln(b)", "ln(b) - ln(a)"], "ln(a) - ln(b)"),
            ("La dérivée de e^x est :", ["e^x", "x.e^x", "1/x", "ln(x)"], "e^x"),
            ("La dérivée de ln(x) est :", ["1/x", "x", "e^x", "ln(x)"], "1/x"),
            ("Si ln(x) = 2, alors x =", ["e²", "2e", "2", "e"], "e²"),
            ("La fonction exp est :", ["Toujours positive", "Toujours négative", "Parfois négative", "Nulle"], "Toujours positive"),
            ("a^n x a^m =", ["a^(n+m)", "a^(n x m)", "a^(n-m)", "a^n + a^m"], "a^(n+m)"),
        ],
        "Maths 5 - Similitudes directes": [
            ("Une similitude directe :", ["Conserve les angles orientés", "Inverse les angles", "Change les angles", "Supprime les angles"], "Conserve les angles orientés"),
            ("Une similitude de rapport k multiplie les longueurs par :", ["k", "k²", "1/k", "2k"], "k"),
            ("Une similitude de rapport k multiplie les aires par :", ["k", "k²", "1/k", "2k"], "k²"),
            ("Une rotation est une similitude de rapport :", ["1", "0", "2", "-1"], "1"),
            ("Une homothétie de rapport 2 est une similitude de rapport :", ["2", "1", "0", "-2"], "2"),
            ("Le centre d'une similitude directe est :", ["Un point fixe", "Toujours l'origine", "Un angle", "Une droite"], "Un point fixe"),
            ("Si k = 1 et angle = 0, la similitude est :", ["Une translation", "Une rotation", "Une homothétie", "Une réflexion"], "Une translation"),
            ("L'écriture complexe d'une similitude directe est de la forme :", ["z' = a.z + b avec a ≠ 0", "z' = a.barre(z) + b", "z' = z² + b", "z' = 1/z + b"], "z' = a.z + b avec a ≠ 0"),
            ("Dans z' = a.z + b, |a| est :", ["Le rapport", "L'angle", "Le centre", "L'image"], "Le rapport"),
            ("Dans z' = a.z + b, arg(a) est :", ["L'angle", "Le rapport", "Le centre", "Le module"], "L'angle"),
        ],
        "SVT 1 - Matériel génétique": [
            ("Le support de l'information génétique est :", ["ADN", "Protéine", "Glucose", "ATP"], "ADN"),
            ("L'ADN se trouve principalement dans :", ["Le noyau", "Le cytoplasme", "La membrane", "La vacuole"], "Le noyau"),
            ("Une molécule d'ADN est formée de :", ["2 brins en double hélice", "1 brin simple", "3 brins", "4 brins"], "2 brins en double hélice"),
            ("Les 4 bases de l'ADN sont :", ["A, T, C, G", "A, U, C, G", "A, T, C, U", "A, B, C, D"], "A, T, C, G"),
            ("A s'apparie toujours avec :", ["T", "C", "G", "A"], "T"),
            ("C s'apparie toujours avec :", ["G", "T", "A", "C"], "G"),
            ("Un nucléotide est formé de :", ["Sucre + phosphate + base", "Sucre seulement", "Protéine + lipide", "Glucose + eau"], "Sucre + phosphate + base"),
            ("La réplication de l'ADN permet :", ["De faire 2 copies identiques", "De détruire l'ADN", "De changer l'ADN", "De faire des protéines"], "De faire 2 copies identiques"),
            ("L'ADN est le même dans :", ["Toutes les cellules d'un même individu", "Chaque cellule différente", "Seulement les gamètes", "Seulement le sang"], "Toutes les cellules d'un même individu"),
            ("Le caryotype, c'est :", ["L'ensemble des chromosomes", "L'ensemble des gènes", "L'ensemble des protéines", "L'ensemble des cellules"], "L'ensemble des chromosomes"),
        ],
        "SVT 2 - Hérédité humaine": [
            ("Un gène est :", ["Une portion d'ADN", "Toute la cellule", "Un chromosome entier", "Un gamète"], "Une portion d'ADN"),
            ("Un allèle est :", ["Une version d'un gène", "Un chromosome", "Une cellule", "Une protéine"], "Une version d'un gène"),
            ("Un individu a pour un gène :", ["2 allèles", "1 allèle", "3 allèles", "4 allèles"], "2 allèles"),
            ("Si les 2 allèles sont identiques, on dit :", ["Homozygote", "Hétérozygote", "Diploïde", "Haploïde"], "Homozygote"),
            ("Si les 2 allèles sont différents, on dit :", ["Hétérozygote", "Homozygote", "Diploïde", "Haploïde"], "Hétérozygote"),
            ("Un allèle dominant :", ["S'exprime même s'il est seul", "Ne s'exprime jamais", "S'exprime seulement à 2", "Disparaît"], "S'exprime même s'il est seul"),
            ("Un allèle récessif :", ["S'exprime seulement s'il est en double", "S'exprime toujours", "Ne s'exprime jamais", "Disparaît"], "S'exprime seulement s'il est en double"),
            ("Le phénotype, c'est :", ["Ce qu'on voit / caractère observable", "Les gènes", "Les chromosomes", "L'ADN"], "Ce qu'on voit / caractère observable"),
            ("Le génotype, c'est :", ["Les allèles qu'on possède", "Ce qu'on voit", "Les protéines", "Les cellules"], "Les allèles qu'on possède"),
            ("L'échiquier de croisement sert à :", ["Prévoir les enfants possibles", "Dessiner une cellule", "Compter les chromosomes", "Faire une prise de sang"], "Prévoir les enfants possibles"),
        ],
        "SVT 3 - Gamétogenèse et cycles sexuels": [
            ("Un gamète humain est :", ["Haploïde n", "Diploïde 2n", "4n", "3n"], "Haploïde n"),
            ("La gamétogenèse, c'est :", ["La fabrication des gamètes", "La fabrication du sang", "La fabrication des os", "La fabrication des muscles"], "La fabrication des gamètes"),
            ("Chez l'homme, les gamètes sont :", ["Les spermatozoïdes", "Les ovules", "Les ovocytes", "Les embryons"], "Les spermatozoïdes"),
            ("Chez la femme, les gamètes sont :", ["Les ovules", "Les spermatozoïdes", "Les embryons", "Les zygotes"], "Les ovules"),
            ("La méiose permet de passer de :", ["2n à n", "n à 2n", "n à n", "2n à 2n"], "2n à n"),
            ("La méiose comprend :", ["2 divisions", "1 division", "3 divisions", "4 divisions"], "2 divisions"),
            ("La spermatogenèse a lieu dans :", ["Les testicules", "Les ovaires", "L'utérus", "Les trompes"], "Les testicules"),
            ("L'ovogenèse a lieu dans :", ["Les ovaires", "Les testicules", "L'utérus", "Les trompes"], "Les ovaires"),
            ("L'ovulation, c'est :", ["La libération de l'ovocyte", "La fécondation", "La nidation", "La naissance"], "La libération de l'ovocyte"),
            ("Le cycle ovarien dure environ :", ["28 jours", "7 jours", "90 jours", "365 jours"], "28 jours"),
        ],
        }

        st.title("📝 Quiz")
        matiere = st.selectbox("1. Choisis ta matière :", ["Maths", "SVT", "Physique-Chimie"])
        if matiere == "Maths":
            liste_chapitres = [k for k in QUIZ if k.startswith("Maths")]
        elif matiere == "SVT":
            liste_chapitres = [k for k in QUIZ if k.startswith("SVT")]
        else:
            liste_chapitres = [k for k in QUIZ if k.startswith("Physique") or k.startswith("Chimie")]
        if len(liste_chapitres) == 0:
            st.warning("Pas encore de chapitre pour cette matière. On l'ajoute bientôt !")
        else:
            chapitre = st.selectbox("2. Choisis ton chapitre :", liste_chapitres)
            questions = QUIZ[chapitre]
            st.subheader(chapitre)
            st.write(f"{len(questions)} questions")
            score = 0
            for i, (q, choix, bonne) in enumerate(questions):
                melange = choix.copy()
                random.Random(q).shuffle(melange)
                rep = st.radio(f"Q{i+1} : {q}", melange, key=f"{matiere}_{chapitre}_{i}")
                if rep == bonne:
                    score += 1
            if st.button("Voir mon score et mon rang"):
                st.session_state.classement.append({"pseudo": c['pseudo'], "chapitre": chapitre, "score": score})
                sauvegarder("classement.json", st.session_state.classement)
                nouveau_rang, nouvelles_stats, total_j = mon_rang(c['pseudo'])
                st.success(f"{c['pseudo']}, ton score : {score} / {len(questions)}")
                st.info(f"🏆 Ton nouveau rang général : {nouveau_rang} / {total_j} | Total général : {nouvelles_stats['total']} pts | Moyenne : {nouvelles_stats['moyenne']}/10")
                if score == len(questions):
                    st.balloons()
