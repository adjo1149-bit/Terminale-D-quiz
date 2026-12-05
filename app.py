import streamlit as st

st.title("Terminale D - Réussite")
st.write("Test avec 2 questions")

# QUESTION 1
st.subheader("Question 1 - Maths : Limite")
q1 = st.radio("Quelle est la limite de 1/x quand x tend vers +infini ?", ["0", "1", "Infini", "Ça n'existe pas"])
if st.button("Valider Question 1"):
    if q1 == "0":
        st.success("Bravo ! C'est juste ✅")
    else:
        st.error("Raté, essaye encore ❌")

st.write("---")

# QUESTION 2
st.subheader("Question 2 - Physique : Cinématique")
q2 = st.radio("Si un objet va à vitesse constante, son accélération est :", ["0", "9.8", "Sa vitesse", "Infini"])
if st.button("Valider Question 2"):
    if q2 == "0":
        st.success("Bravo ! C'est juste ✅")
    else:
        st.error("Raté, essaye encore ❌")
