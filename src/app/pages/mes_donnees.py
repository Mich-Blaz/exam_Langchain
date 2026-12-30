import streamlit as st


def render():
    st.markdown('<h2 class="section-title">Mes données</h2><p class="section-copy">Un aperçu de votre espace personnel. Remplacez ces exemples par vos données métier.</p>', unsafe_allow_html=True)
    left, right = st.columns(2)
    with left:
        st.markdown('<div class="info-card"><div class="card-label">Profil collaborateur</div><h3>Informations personnelles</h3><p>Nom : À renseigner<br>Équipe : À renseigner<br>Site : À renseigner</p></div>', unsafe_allow_html=True)
    with right:
        st.markdown('<div class="info-card"><div class="card-label">Espace de travail</div><h3>Vos ressources</h3><p>Ajoutez ici vos indicateurs, documents ou raccourcis vers les outils de votre équipe.</p></div>', unsafe_allow_html=True)

