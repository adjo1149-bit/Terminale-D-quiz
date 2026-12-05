import streamlit as st

st.title("Terminale D - Réussite")
st.write("Bienvenue ! Révise en t'amusant.")

matiere = st.selectbox("Choisis ta matière", ["Maths", "Physique", "SVT"])

if matiere == "Maths":
    st.write("Chapitre 1 : Continuité / Limite")
    st.write("Chapitre 2 : Étude de fonction")
    st.write("Chapitre 3 : Complexe")
    st.write("Chapitre 4 : LN")
elif matiere == "Physique":
    st.write("Chapitre 1 : Cinématique d'un point")
    st.write("Chapitre 2 : Gravitation")
elif matiere == "SVT":
    st.write("Chapitre 1 : Information génétique")
    st.write("Chapitre 2 : Hérédité humaine") 
