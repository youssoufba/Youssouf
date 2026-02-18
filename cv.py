import streamlit as st

# Configuration de la page
st.set_page_config(page_title="CV - Youssouf Ba ", page_icon="📍", layout="wide")

# --- SIDEBAR (Contact & Langues) ---
st.sidebar.title("👤 Contact")
[span_1](start_span)st.sidebar.write("📍 **Adresse:** Cite Soprim Extension , Dakar[span_1](end_span)")
[span_2](start_span)st.sidebar.write("📞 **Téléphone:** 77 312 99 97 [span_2](end_span)")
[span_3](start_span)st.sidebar.write("📧 **Email:** youssoufba726@gmail.com[span_3](end_span)")
[span_4](start_span)st.sidebar.write("🎂 **Âge:** 23 ans[span_4](end_span)")

st.sidebar.markdown("---")
st.sidebar.title("🌍 Langues")
[span_5](start_span)st.sidebar.write("- **Français:** Courant[span_5](end_span)")
[span_6](start_span)st.sidebar.write("- **Wolof:** Courant[span_6](end_span)")
[span_7](start_span)st.sidebar.write("- **Anglais:** Intermédiaire[span_7](end_span)")

# --- CORPS DU CV ---
[span_8](start_span)st.title("Youssouf ba [span_8](end_span)")
[span_9](start_span)st.subheader("Étudiant en BTS Géomatique[span_9](end_span)")

# Objectif professionnel
st.markdown("---")
st.write("### 🎯 Objectif Professionnel")
[span_10](start_span)st.write("> Étudiant en BTS Géomatique au CEDT Le G15 de Dakar, je recherche un stage académique en géomatique afin de mettre en pratique mes compétences en cartographie, analyse spatiale et collecte de données terrain.[span_10](end_span)")
[span_11](start_span)st.write("Motivé, rigoureux et orienté résultats, je souhaite contribuer efficacement aux projets d'aménagement et de gestion territoriale.[span_11](end_span)")

# Formation
st.write("### 🎓 Formation")
col_f1, col_f2 = st.columns(2)
with col_f1:
    [span_12](start_span)st.write("**BTS Géomatique (2024 - En cours)**[span_12](end_span)")
    [span_13](start_span)st.caption("CEDT Le G15 - Dakar[span_13](end_span)")
    [span_14](start_span)st.write("- Cartographie numérique, SIG, Topographie, Analyse spatiale[span_14](end_span)")
with col_f2:
    [span_15](start_span)st.write("**Baccalauréat (2022-2023)**[span_15](end_span)")
    [span_16](start_span)st.caption(" Eureka Fc - Dakar[span_16](end_span)")

# Expérience Professionnelle
st.write("### 💼 Expérience Professionnelle")
[span_17](start_span)st.write("**Stage - Architecture (Modelisation 3d )**[span_17](end_span)")
[span_18](start_span)st.write("- Diagnostic technique, maintenance préventive et corrective[span_18](end_span)")
[span_19](start_span)st.write("- Travail en équipe, respect des délais et des normes de sécurité[span_19](end_span)")
[span_20](start_span)st.info("Cette expérience démontre ma discipline, ma technicité et ma rigueur.[span_20](end_span)")

# Compétences
st.write("### 🛠 Compétences")
tab1, tab2 = st.tabs(["Techniques (Géomatique)", "Transversales"])

with tab1:
    c1, c2, c3 = st.columns(3)
    with c1:
        [span_21](start_span)st.write("**Logiciels SIG & DAO**[span_21](end_span)")
        [span_22](start_span)st.write("- QGIS & ArcGIS[span_22](end_span)")
        [span_23](start_span)st.write("- AutoCAD[span_23](end_span)")
    with c2:
        [span_24](start_span)st.write("**Terrain**[span_24](end_span)")
        [span_25](start_span)st.write("- Collecte GPS[span_25](end_span)")
        [span_26](start_span)st.write("- Géoréférencement[span_26](end_span)")
    with c3:
        [span_27](start_span)st.write("**Bureautique**[span_27](end_span)")
        [span_28](start_span)st.write("- Pack Office (Word, Excel, PPT)[span_28](end_span)")

with tab2:
    [span_29](start_span)st.write("- Analyse et esprit critique[span_29](end_span)")
    [span_30](start_span)st.write("- Organisation et gestion du temps[span_30](end_span)")
    [span_31](start_span)st.write("- Travail en équipe et Leadership[span_31](end_span)")
    [span_32](start_span)st.write("- Communication professionnelle[span_32](end_span)")

st.markdown("---")
st.caption("CV interactif généré avec Streamlit")