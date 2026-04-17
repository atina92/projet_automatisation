# C1 – Interface Streamlit
#
# Expose l'agent via une interface web.
# Lancement : streamlit run app.py

import streamlit as st
from agent import creer_agent, tools

# ── Configuration de la page ──────────────────────────────────────────────────
st.set_page_config(page_title="Agent Financier", page_icon="💼", layout="wide")
st.title("💼 Agent Financier IA")

# ── Sidebar : liste des outils disponibles ────────────────────────────────────
with st.sidebar:
    st.header("🛠️ Outils disponibles")
    for tool in tools:
        st.markdown(f"**{tool.name}**")
        st.caption(tool.description[:80] + "...")

    st.divider()

    # Bouton pour réinitialiser la conversation
    if st.button("🔄 Réinitialiser la conversation", use_container_width=True):
        st.session_state.historique = []
        st.rerun()

# ── Initialisation de l'historique et de l'agent en session ──────────────────
# st.session_state permet de conserver des données entre les interactions
if "historique" not in st.session_state:
    st.session_state.historique = []

if "agent" not in st.session_state:
    with st.spinner("Initialisation de l'agent..."):
        st.session_state.agent = creer_agent()

# ── Affichage de l'historique des échanges ────────────────────────────────────
for echange in st.session_state.historique:
    with st.chat_message("user"):
        st.write(echange["question"])
    with st.chat_message("assistant"):
        st.write(echange["reponse"])

# ── Champ de saisie en bas de page ───────────────────────────────────────────
question = st.chat_input("Posez votre question...")

if question:
    # Afficher la question immédiatement
    with st.chat_message("user"):
        st.write(question)

    # Appeler l'agent et afficher la réponse
    with st.chat_message("assistant"):
        with st.spinner("Réflexion en cours..."):
            result = st.session_state.agent.invoke({"input": question})
            reponse = result["output"]
        st.write(reponse)

    # Sauvegarder dans l'historique
    st.session_state.historique.append({
        "question": question,
        "reponse": reponse
    })
