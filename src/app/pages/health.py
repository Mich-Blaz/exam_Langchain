import streamlit as st


def render():
    st.markdown('<h2 class="section-title">Le groupe</h2><p class="section-copy">Quelques repères pour découvrir les activités et les engagements de l’entreprise.</p>', unsafe_allow_html=True)
    cards = [
        ("Notre mission", "Inventer des solutions durables", "Mettre la technologie au service d’une mobilité plus sûre, plus responsable et plus accessible."),
        ("Nos métiers", "Des expertises complémentaires", "Des équipes conçoivent, fabriquent et entretiennent des systèmes de haute technologie."),
        ("Nos engagements", "Préparer l’avenir", "La qualité, la sécurité et la réduction de l’impact environnemental guident nos actions."),
    ]
    for column, (label, title, copy) in zip(st.columns(3), cards):
        with column:
            st.markdown(f'<div class="info-card"><div class="card-label">{label}</div><h3>{title}</h3><p>{copy}</p></div>', unsafe_allow_html=True)

