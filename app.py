import streamlit as st
import json
import os
import random
import time
from datetime import datetime, date
st.set_page_config(page_title="Terminale D - Reussite", layout="wide")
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
def verifier_temps():
    temps_data = charger("temps.json", {})
    aujourd_hui = str(date.today())
    if aujourd_hui not in temps_data:
        temps_data[aujourd_hui] = 0
    temps_utilise = temps_data[aujourd_hui] + (time.time() - st.session_state.debut_session)
    temps_restant = 10800 - temps_utilise
    if temps_restant <= 0:
        st.error("Tu as deja utilise 3h aujourd'hui ! Reviens demain.")
        st.stop()
    h = int(temps_restant // 3600)
    m = int((temps_restant % 3600) // 60)
    st.info(f"Temps restant aujourd'hui : {h}h {m}min | Limite : 3h par jour")
    return temps_data, aujourd_hui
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
if st.session_state.compte is None:
    st.title("Terminale D - Reussite")
    st.write("Apprendre + Jouer + Progresser")
    st.write("Limite : 3h par jour")
    st.write("---")
    choix = st.radio("Tu as deja un compte ?", ["Non, je cree mon compte", "Oui, j'ai deja un compte"])
    if choix == "Non, je cree mon compte":
        nom = st.text_input("Nom")
        prenom = st.text_input("Prenom")
        classe = st.selectbox("Classe", ["Terminale D", "Terminale C", "Terminale A"])
        pseudo = st.text_input("Pseudo")
        mdp = st.text_input("Mot de passe", type="password")
        if st.button("Creer mon compte"):
            if nom and prenom and pseudo and mdp:
                if pseudo in st.session_state.comptes_crees:
                    st.warning("Ce pseudo existe deja")
                else:
                    nouveau = {"nom": nom, "prenom": prenom, "classe": classe, "pseudo": pseudo, "mdp": mdp}
                    st.session_state.comptes_crees[pseudo] = nouveau
                    sauvegarder("comptes.json", st.session_state.comptes_crees)
                    st.session_state.compte = nouveau
                    st.rerun()
            else:
                st.warning("Remplis tout")
    if choix == "Oui, j'ai deja un compte":
        pseudo2 = st.text_input("Ton Pseudo")
        mdp2 = st.text_input("Ton Mot de passe", type="password")
        if st.button("Entrer dans mon compte"):
            if pseudo2 in st.session_state.comptes_crees and st.session_state.comptes_crees[pseudo2]["mdp"] == mdp2:
                st.session_state.compte = st.session_state.comptes_crees[pseudo2]
                st.rerun()
            else:
                st.error("Pseudo ou mot de passe faux")
    st.write("A faire verifier par ton prof")
if st.session_state.compte is not None:
    c = st.session_state.compte
    verifier_temps()
    col1, col2, col3, col4, col5 = st.columns(5)
    with col1:
        if st.button("Accueil"):
            st.session_state.page = "Accueil"
            st.rerun()
    with col2:
        if st.button("Quiz"):
            st.session_state.page = "Quiz"
            st.rerun()
    with col3:
        if st.button("Classement"):
            st.session_state.page = "Classement"
            st.rerun()
    with col4:
        if st.button("Profil"):
            st.session_state.page = "Profil"
            st.rerun()
    with col5:
        if st.button("Deconnexion"):
            st.session_state.compte = None
            st.rerun()
    st.write("---")
    rang, mes_stats, total_joueurs = mon_rang(c['pseudo'])
    if rang:
        st.write(f"Connecte : {c['pseudo']} | Classe : {c['classe']} | Rang : {rang}/{total_joueurs} | Total : {mes_stats['total']} pts")
    else:
        st.write(f"Connecte : {c['pseudo']} | Classe : {c['classe']} | Fais ton 1er quiz pour avoir un rang !")
    if st.session_state.page == "Accueil":
        st.title(f"Salut {c['prenom']} !")
        st.write("Bienvenue sur Terminale D - Reussite")
        st.write("Maths : Maths 1 a 5 - 50 questions")
        st.write("SVT : SVT 1 a 3 - 30 questions")
        st.write("Physique-Chimie : bientot")
        st.write("Tu as droit a 3h par jour sur l'appli.")
        if rang:
            st.success(f"Ton rang : {rang} sur {total_joueurs} | Total : {mes_stats['total']} pts | Moyenne : {mes_stats['moyenne']}/10")
    if st.session_state.page == "Profil":
        st.title(f"Profil de {c['pseudo']}")
        st.write(f"Nom : {c['prenom']} {c['nom']}")
        st.write(f"Classe : {c['classe']}")
        st.write(f"Pseudo : {c['pseudo']}")
        st.write("---")
        if rang:
            st.subheader("Mes stats generales")
            st.write(f"Rang : {rang} / {total_joueurs}")
            st.write(f"Total : {mes_stats['total']} points")
            st.write(f"Moyenne : {mes_stats['moyenne']} / 10")
            st.write(f"Quiz faits : {mes_stats['nb_quiz']}")
            st.write("---")
            st.subheader("Mon historique")
            mes_scores = [s for s in st.session_state.classement if s["pseudo"] == c['pseudo']]
            for s in reversed(mes_scores):
                st.write(f"- {s['chapitre']} : {s['score']}/10")
        else:
            st.write("Tu n'as pas encore fait de quiz.")
    if st.session_state.page == "Classement":
        st.title("Classement General")
        st.write("On additionne tous tes scores.")
        liste = classement_general()
        if len(liste) == 0:
            st.write("Pas encore de score.")
        else:
            for i, u in enumerate(liste):
                if i == 0:
                    medal = "🥇"
                elif i == 1:
                    medal = "🥈"
                elif i == 2:
                    medal = "🥉"
                else:
                    medal = f"{i+1}."
                toi = " <- C'EST TOI" if u["pseudo"] == c['pseudo'] else ""
                st.write(f"{medal} **{u['pseudo']}** - Total : {u['total']} pts | Moyenne : {u['moyenne']}/10 | Quiz : {u['nb_quiz']}{toi}")
    if st.session_state.page == "Quiz":
        QUIZ = {
        "Maths 1 - Limites, Continuite, Suites, Derivation": [
            ("Si f est derivable en a, alors f est :", ["Continue en a", "Discontinue en a", "Constante", "Non definie"], "Continue en a"),
            ("lim (1/x) quand x -> +infini vaut :", ["0", "1", "+infini", "-infini"], "0"),
            ("Une suite arithmetique de raison r : chaque terme =", ["Precedent + r", "Precedent x r", "Precedent - r", "Precedent / r"], "Precedent + r"),
            ("Une suite geometrique de raison q : chaque terme =", ["Precedent + q", "Precedent x q", "Precedent - q", "Precedent / q"], "Precedent x q"),
            ("Si lim f(x) = f(a) quand x -> a, alors f est :", ["Continue en a", "Derivable en a", "Periodique", "Constante"], "Continue en a"),
            ("La derivee de x2 est :", ["2x", "x", "x2", "2"], "2x"),
            ("La derivee de 1/x est :", ["-1/x2", "1/x2", "ln(x)", "x"], "-1/x2"),
            ("Si f'(x) > 0, alors f est :", ["Croissante", "Decroissante", "Constante", "Periodique"], "Croissante"),
            ("Le theoreme des valeurs intermediaires sert a :", ["Montrer l'existence d'une solution de f(x)=m", "Calculer une derivee", "Trouver une limite", "Dessiner une courbe"], "Montrer l'existence d'une solution de f(x)=m"),
            ("Une fonction continue sur [a,b] et strictement monotone est :", ["Une bijection", "Une constante", "Periodique", "Discontinue"], "Une bijection"),
        ],
        "Maths 2 - Etude de fonctions": [
            ("Si f'(x) > 0 sur un intervalle, f est :", ["Croissante", "Decroissante", "Constante", "Periodique"], "Croissante"),
            ("Si f'(x) < 0 sur un intervalle, f est :", ["Croissante", "Decroissante", "Constante", "Periodique"], "Decroissante"),
            ("Un point ou f' s'annule en changeant de signe est :", ["Un extremum", "Une asymptote", "Un point de discontinuite", "Un zero"], "Un extremum"),
            ("Si f'(x) = 0 et f''(x) > 0, on a un :", ["Maximum", "Minimum", "Point d'inflexion", "Rien"], "Minimum"),
            ("Une asymptote verticale a pour equation :", ["x = a", "y = a", "y = ax + b", "y = 0"], "x = a"),
            ("Une asymptote horizontale a pour equation :", ["x = a", "y = l", "y = ax + b", "x = 0"], "y = l"),
            ("La courbe de f et celle de f' : f' donne :", ["Les variations de f", "La valeur de f", "L'aire", "Le volume"], "Les variations de f"),
            ("Pour etudier f, on commence par :", ["Son ensemble de definition", "Sa derivee seconde", "Son graphe", "Son inverse"], "Son ensemble de definition"),
            ("Si lim f(x) = +infini quand x -> a, la droite x = a est :", ["Asymptote verticale", "Asymptote horizontale", "Tangente", "Secante"], "Asymptote verticale"),
            ("Le tableau de variation resume :", ["Les limites et les variations", "Les couleurs", "Les valeurs de x", "Les unites"], "Les limites et les variations"),
        ],
        "Maths 3 - Nombres complexes": [
            ("Que vaut i2 ?", ["1", "-1", "0", "i"], "-1"),
            ("La partie reelle de z = 3 + 2i est :", ["3", "2", "2i", "5"], "3"),
            ("La partie imaginaire de z = 3 + 2i est :", ["3", "2", "2i", "5"], "2"),
            ("Le conjugue de 3 + 2i est :", ["3 - 2i", "3 + 2i", "-3 + 2i", "-3 - 2i"], "3 - 2i"),
            ("Le module de z = 3 + 4i est :", ["5", "7", "1", "12"], "5"),
            ("Si z = a + bi, |z|2 =", ["a2 + b2", "a2 - b2", "a + b", "a2 x b2"], "a2 + b2"),
            ("z x son conjugue =", ["|z|2", "0", "1", "z2"], "|z|2"),
            ("Un nombre imaginaire pur a pour partie reelle :", ["0", "1", "i", "2"], "0"),
            ("Pour resoudre z2 + 1 = 0, on trouve :", ["z = i ou z = -i", "z = 1", "z = 0", "Pas de solution"], "z = i ou z = -i"),
            ("La forme trigonometrique de z sert a :", ["Calculer facilement les puissances et produits", "Dessiner un carre", "Trouver une limite", "Resoudre une equation du 1er degre"], "Calculer facilement les puissances et produits"),
        ],
        "Maths 4 - Log, Exp, Puissance": [
            ("Que vaut ln(e) ?", ["0", "1", "e", "10"], "1"),
            ("Que vaut ln(1) ?", ["0", "1", "e", "-1"], "0"),
            ("Que vaut e^0 ?", ["0", "1", "e", "10"], "1"),
            ("ln(a x b) =", ["ln(a) + ln(b)", "ln(a) x ln(b)", "ln(a) - ln(b)", "ln(a) / ln(b)"], "ln(a) + ln(b)"),
            ("ln(a / b) =", ["ln(a) - ln(b)", "ln(a) + ln(b)", "ln(a) x ln(b)", "ln(b) - ln(a)"], "ln(a) - ln(b)"),
            ("La derivee de e^x est :", ["e^x", "x.e^x", "1/x", "ln(x)"], "e^x"),
            ("La derivee de ln(x) est :", ["1/x", "x", "e^x", "ln(x)"], "1/x"),
            ("Si ln(x) = 2, alors x =", ["e2", "2e", "2", "e"], "e2"),
            ("La fonction exp est :", ["Toujours positive", "Toujours negative", "Parfois negative", "Nulle"], "Toujours positive"),
            ("a^n x a^m =", ["a^(n+m)", "a^(n x m)", "a^(n-m)", "a^n + a^m"], "a^(n+m)"),
        ],
        "Maths 5 - Similitudes directes": [
            ("Une similitude directe :", ["Conserve les angles orientes", "Inverse les angles", "Change les angles", "Supprime les angles"], "Conserve les angles orientes"),
            ("Une similitude de rapport k multiplie les longueurs par :", ["k", "k2", "1/k", "2k"], "k"),
            ("Une similitude de rapport k multiplie les aires par :", ["k", "k2", "1/k", "2k"], "k2"),
            ("Une rotation est une similitude de rapport :", ["1", "0", "2", "-1"], "1"),
            ("Une homothetie de rapport 2 est une similitude de rapport :", ["2", "1", "0", "-2"], "2"),
            ("Le centre d'une similitude directe est :", ["Un point fixe", "Toujours l'origine", "Un angle", "Une droite"], "Un point fixe"),
            ("Si k = 1 et angle = 0, la similitude est :", ["Une translation", "Une rotation", "Une homothetie", "Une reflexion"], "Une translation"),
            ("L'ecriture complexe d'une similitude directe est de la forme :", ["z' = a.z + b avec a different de 0", "z' = a.barre(z) + b", "z' = z2 + b", "z' = 1/z + b"], "z' = a.z + b avec a different de 0"),
            ("Dans z' = a.z + b, |a| est :", ["Le rapport", "L'angle", "Le centre", "L'image"], "Le rapport"),
            ("Dans z' = a.z + b, arg(a) est :", ["L'angle", "Le rapport", "Le centre", "Le module"], "L'angle"),
        ],
        "SVT 1 - Materiel genetique": [
            ("Le support de l'information genetique est :", ["ADN", "Proteine", "Glucose", "ATP"], "ADN"),
            ("L'ADN se trouve principalement dans :", ["Le noyau", "Le cytoplasme", "La membrane", "La vacuole"], "Le noyau"),
            ("Une molecule d'ADN est formee de :", ["2 brins en double helice", "1 brin simple", "3 brins", "4 brins"], "2 brins en double helice"),
            ("Les 4 bases de l'ADN sont :", ["A, T, C, G", "A, U, C, G", "A, T, C, U", "A, B, C, D"], "A, T, C, G"),
            ("A s'apparie toujours avec :", ["T", "C", "G", "A"], "T"),
            ("C s'apparie toujours avec :", ["G", "T", "A", "C"], "G"),
            ("Un nucleotide est forme de :", ["Sucre + phosphate + base", "Sucre seulement", "Proteine + lipide", "Glucose + eau"], "Sucre + phosphate + base"),
            ("La replication de l'ADN permet :", ["De faire 2 copies identiques", "De detruire l'ADN", "De changer l'ADN", "De faire des proteines"], "De faire 2 copies identiques"),
            ("L'ADN est le meme dans :", ["Toutes les cellules d'un meme individu", "Chaque cellule differente", "Seulement les gametes", "Seulement le sang"], "Toutes les cellules d'un meme individu"),
            ("Le caryotype, c'est :", ["L'ensemble des chromosomes", "L'ensemble des genes", "L'ensemble des proteines", "L'ensemble des cellules"], "L'ensemble des chromosomes"),
        ],
        "SVT 2 - Heredite humaine": [
            ("Un gene est :", ["Une portion d'ADN", "Toute la cellule", "Un chromosome entier", "Un gamete"], "Une portion d'ADN"),
            ("Un allele est :", ["Une version d'un gene", "Un chromosome", "Une cellule", "Une proteine"], "Une version d'un gene"),
            ("Un individu a pour un gene :", ["2 alleles", "1 allele", "3 alleles", "4 alleles"], "2 alleles"),
            ("Si les 2 alleles sont identiques, on dit :", ["Homozygote", "Heterozygote", "Diploide", "Haploide"], "Homozygote"),
            ("Si les 2 alleles sont differents, on dit :", ["Heterozygote", "Homozygote", "Diploide", "Haploide"], "Heterozygote"),
            ("Un allele dominant :", ["S'exprime meme s'il est seul", "Ne s'exprime jamais", "S'exprime seulement a 2", "Disparait"], "S'exprime meme s'il est seul"),
            ("Un allele recessif :", ["S'exprime seulement s'il est en double", "S'exprime toujours", "Ne s'exprime jamais", "Disparait"], "S'exprime seulement s'il est en double"),
            ("Le phenotype, c'est :", ["Ce qu'on voit / caractere observable", "Les genes", "Les chromosomes", "L'ADN"], "Ce qu'on voit / caractere observable"),
            ("Le genotype, c'est :", ["Les alleles qu'on possede", "Ce qu'on voit", "Les proteines", "Les cellules"], "Les alleles qu'on possede"),
            ("L'echiquier de croisement sert a :", ["Prevoir les enfants possibles", "Dessiner une cellule", "Compter les chromosomes", "Faire une prise de sang"], "Prevoir les enfants possibles"),
        ],
        "SVT 3 - Gametogenese et cycles sexuels": [
            ("Un gamete humain est :", ["Haploide n", "Diploide 2n", "4n", "3n"], "Haploide n"),
            ("La gametogenese, c'est :", ["La fabrication des gametes", "La fabrication du sang", "La fabrication des os", "La fabrication des muscles"], "La fabrication des gametes"),
            ("Chez l'homme, les gametes sont :", ["Les spermatozoides", "Les ovules", "Les ovocytes", "Les embryons"], "Les spermatozoides"),
            ("Chez la femme, les gametes sont :", ["Les ovules", "Les spermatozoides", "Les embryons", "Les zygotes"], "Les ovules"),
            ("La meiose permet de passer de :", ["2n a n", "n a 2n", "n a n", "2n a 2n"], "2n a n"),
            ("La meiose comprend :", ["2 divisions", "1 division", "3 divisions", "4 divisions"], "2 divisions"),
            ("La spermatogenese a lieu dans :", ["Les testicules", "Les ovaires", "L'uterus", "Les trompes"], "Les testicules"),
            ("L'ovogenese a lieu dans :", ["Les ovaires", "Les testicules", "L'uterus", "Les trompes"], "Les ovaires"),
            ("L'ovulation, c'est :", ["La liberation de l'ovocyte", "La fecondation", "La nidation", "La naissance"], "La liberation de l'ovocyte"),
            ("Le cycle ovarien dure environ :", ["28 jours", "7 jours", "90 jours", "365 jours"], "28 jours"),
        ],
        }
        st.title("Quiz")
        matiere = st.selectbox("1. Choisis ta matiere :", ["Maths", "SVT", "Physique-Chimie"])
        if matiere == "Maths":
            liste_chapitres = [k for k in QUIZ if k.startswith("Maths")]
        if matiere == "SVT":
            liste_chapitres = [k for k in QUIZ if k.startswith("SVT")]
        if matiere == "Physique-Chimie":
            liste_chapitres = []
        if len(liste_chapitres) == 0:
            st.warning("Pas encore de chapitre pour cette matiere. On l'ajoute bientot !")
        if len(liste_chapitres) > 0:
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
                st.info(f"Ton nouveau rang : {nouveau_rang} / {total_j} | Total : {nouvelles_stats['total']} pts | Moyenne : {nouvelles_stats['moyenne']}/10")
                if score == len(questions):
                    st.balloons()
