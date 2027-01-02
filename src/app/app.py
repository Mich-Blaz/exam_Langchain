"""Portail de démonstration Streamlit."""

import base64
from pathlib import Path

import streamlit as st

from pages.health import render as render_health
from pages.login import render_login
from pages.mes_donnees import render as render_mes_donnees
from pages.presentation import render as render_presentation




app_dir = Path(__file__).parent
css_path = app_dir / "style.css"
logo_path = app_dir / "assets" / "safran-group-com-brandmark.svg"
font_path = app_dir / "assets" / "fonts" / "CreatoDisplay-ExtraBoldItalic.otf"

favicon_path = app_dir / "assets" / "favicon_safran.svg"

st.set_page_config(
    page_title="Portail Safran | Espace collaborateur",
    layout="wide",
    initial_sidebar_state="collapsed",
    page_icon=favicon_path
)
# Charge le CSS et insère la police locale si le fichier est présent.
if css_path.exists():
    css = css_path.read_text(encoding="utf-8")

    if font_path.exists():
        font_data = base64.b64encode(font_path.read_bytes()).decode("ascii")
        css = css.replace("CREATO_FONT_DATA", font_data)

    st.markdown(f"<style>{css}</style>", unsafe_allow_html=True)


sections = [
    ("Mes données", render_mes_donnees),
    ("Mes données 2", render_mes_donnees),
    ("Le groupe", render_health),
    ("Présentation", render_presentation),
]

if not st.session_state.get("connecte", False):
    render_login()

else:
    # Rangée de largeur naturelle : marque, navigation, déconnexion.
    with st.container(
        key="app-header",
        horizontal=True,
        wrap=True,
        horizontal_alignment="distribute",
        vertical_alignment="center",
        gap="small",
    ):
        with st.container(
            key="header-brand",
            horizontal=True,
            wrap=False,
            vertical_alignment="center",
            gap="small",
        ):
            if logo_path.exists():
                st.image(str(logo_path), width=170)

            st.markdown(
                '<span class="brand-caption">'
                "Mon Appli Code Tester/Reviewer Langchain"
                "</span>",
                unsafe_allow_html=True,
            )

        section_labels = [label for label, _ in sections]

        selected_section = st.segmented_control(
            "Navigation",
            section_labels,
            default=section_labels[0],
            key="section-navigation",
            label_visibility="collapsed",
            width="content",
            wrap=True,
        )

        if st.button("Déconnexion", key="logout", width="content"):
            st.session_state["connecte"] = False
            st.rerun()

    # Le contenu reste sous le bandeau, sans panneau fixe ni superposition.
    with st.container(key="page-content"):          

        session_id = f'<div class="eyebrow">{st.session_state.get("session_id", "")}</div>'
  
        st.markdown(
            '<div class="eyebrow">User Test Coding Agent</div>'
            f'<h1 class="page-heading">Bienvenue dans votre espace {st.session_state.get("username", "")}</h1>'
            f'{session_id}'
            '<p class="page-intro">'
            "Retrouvez les informations essentielles du groupe et de votre profil."
            "</p>",
            unsafe_allow_html=True,
        )

        if selected_section is not None:
            render_section = dict(sections)[selected_section]
            render_section()