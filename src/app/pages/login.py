import streamlit as st
from pathlib import Path  
app_dir = Path(__file__).parent.parent
logo_path = app_dir / "assets" / "safran-group-com-brandmark.svg"

if logo_path.exists():
    svg_logo = logo_path.read_text(encoding="utf-8")
    html_logo = f'<div class="login-brand">{svg_logo}</div>'
else:
    html_logo = '<div class="login-brand">SAFRAN</div>'
def render_login():
    """Affiche l’écran d’accueil avant connexion."""
    with st.container(key="login-page",horizontal_alignment ="center"):
        with st.container(key="login-card",horizontal_alignment ="center"):
            st.markdown(
                            """
                            <style>
                            /* Le conteneur occupe la hauteur de la fenêtre et centre la carte */
                            .st-key-login-page {
                                min-height: 100vh;
                                display: flex;
                                align-items: center;
                                justify-content: center;
                            }

                            /* Largeur de la carte */
                            .st-key-login-card {
                                width: min(460px, calc(100vw - 32px));
                            }
                            </style>
                            """,
                            unsafe_allow_html=True,
                        )
            st.markdown(
                f'{html_logo}'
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

