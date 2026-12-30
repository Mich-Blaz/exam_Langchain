"""Portail de démonstration Streamlit."""
import base64
from pathlib import Path

import streamlit as st
from pages.health import render as render_health
from pages.login import render_login
from pages.mes_donnees import render as render_mes_donnees
from pages.presentation import render as render_presentation

st.set_page_config(page_title="Portail Safran | Espace collaborateur", page_icon="✦", layout="wide", initial_sidebar_state="collapsed")
css_path = Path(__file__).with_name("style.css")

logo_path = Path(__file__).parent / "assets" / "safran-group-com-brandmark.svg"
logo_data = base64.b64encode(logo_path.read_bytes()).decode("ascii")
logo_html = f'<img class="brand-logo" src="data:image/svg+xml;base64,{logo_data}" alt="Logo">'
if css_path.exists():
    css = css_path.read_text(encoding="utf-8")
    font_path = Path(__file__).parent / "assets" / "fonts" / "CreatoDisplay-ExtraBoldItalic.otf"
    if font_path.exists():
        font_data = base64.b64encode(font_path.read_bytes()).decode("ascii")
        css = css.replace("CREATO_FONT_DATA", font_data)
    st.markdown(f"<style>{css}</style>", unsafe_allow_html=True)

# Personnalisez ici le nom, l’ordre et le contenu des onglets.
sections = [("Le groupe", render_health), ("Mes données", render_mes_donnees), ("Présentation", render_presentation)]
if not st.session_state.get("connecte", False):
    render_login()
else:
    with st.container(key="topbar"):
        brand, navigation, action = st.columns([0.24, 0.62, 0.14], vertical_alignment="center")
        with brand:
            st.markdown(f'<div class="brand">{logo_html}<span class="brand-divider"></span><span class="brand-caption">PORTAIL COLLABORATEUR</span></div>', unsafe_allow_html=True)
        with navigation:
            tabs = st.tabs([label for label, _ in sections])
            for tab, (_, render_section) in zip(tabs, sections):
                with tab:
                    st.markdown('<div class="eyebrow">ESPACE COLLABORATEUR</div><h1 class="page-heading">Bienvenue dans votre espace</h1><p class="page-intro">Retrouvez les informations essentielles du groupe et de votre profil.</p>', unsafe_allow_html=True)
                    render_section()
        with action:
            if st.button("Déconnexion", key="logout", use_container_width=True):
                st.session_state["connecte"] = False
                st.rerun()