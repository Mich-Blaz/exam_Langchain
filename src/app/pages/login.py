import streamlit as st
from pathlib import Path  

from .utils_login import login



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
                '<div class="login-kicker">PORTAIL Utilisateurs</div>'
                '<h1 class="login-title">Bienvenue</h1>'
                '<p class="login-copy">Connectez-vous pour accèder au test coding agent</p>',
                unsafe_allow_html=True,
            )
            user_id = st.text_input("Username",required = True,persist_state = "session",key = 'username')
            pwd = st.text_input("Password",required = True,type = 'password')
            if st.button("Accéder à mon espace", type="primary", key="login",disabled = not bool(user_id and pwd)):
                is_auth , comment = login(st.session_state.username,pwd)
                if is_auth:
                    st.success(f'{st.session_state.username} is well connected !')
                    st.session_state['session_id'] = comment.get('session_id')
                    st.session_state["connecte"] = True
                    st.rerun()
                else:
                    st.error(comment.get('detail'))
            st.markdown('<div class="login-footnote">Espace sécurisé · Portail interne</div>', unsafe_allow_html=True)

