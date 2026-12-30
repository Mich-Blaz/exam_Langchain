import streamlit as st


def render():
    st.markdown('<h2 class="section-title">Présentation</h2><p class="section-copy">Une page d’introduction claire, à adapter à votre organisation et à vos équipes.</p>', unsafe_allow_html=True)
    st.markdown('<div class="info-card"><div class="card-label">À propos</div><h3>La technologie au service du progrès</h3><p>Présentez ici votre entreprise, ses activités et les informations utiles aux personnes qui découvrent le portail. Vous pouvez modifier ce texte directement dans <code>pages/presentation.py</code>.</p></div>', unsafe_allow_html=True)

