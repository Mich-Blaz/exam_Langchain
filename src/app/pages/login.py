import streamlit as st


def render_login():
    """Affiche l’écran d’accueil avant connexion."""
    with st.container(key="login-page"):
        with st.container(key="login-card"):
            st.markdown(
                '<div class="login-brand"><span class="login-brand-mark">S</span><span>SAFRAN</span></div>'
                '<div class="login-kicker">PORTAIL COLLABORATEUR</div>'
                '<h1 class="login-title">Bienvenue</h1>'
                '<p class="login-copy">Connectez-vous pour accéder à votre espace et aux informations du groupe.</p>',
                unsafe_allow_html=True,
            )
            if st.button("Accéder à mon espace", type="primary", key="login"):
                # Démonstration : branchez ici le service d’authentification.
                st.session_state["connecte"] = True
                st.rerun()
            st.markdown('<div class="login-footnote">Espace sécurisé · Portail interne</div>', unsafe_allow_html=True)

