import streamlit as st

from components.sidebar import render_sidebar
from components.header import render_header
from components.chat import render_chat
from components.input import render_input

from utils.api import get_chat   # <-- NEW

# -------------------------
# Page Config
# -------------------------
st.set_page_config(
    page_title="ConverseAI",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# -------------------------
# Session State
# -------------------------

if "session_id" not in st.session_state:
    st.session_state.session_id = "default"

if "messages" not in st.session_state:
    st.session_state.messages = []

# -------------------------
# Load chat when session changes
# -------------------------

if "loaded_session" not in st.session_state:
    st.session_state.loaded_session = ""

if st.session_state.loaded_session != st.session_state.session_id:

    st.session_state.messages = get_chat(
        st.session_state.session_id
    )

    st.session_state.loaded_session = st.session_state.session_id

# -------------------------
# Custom CSS
# -------------------------

# with open("styles/style.css", encoding="utf-8") as f:
#     st.markdown(
#         f"<style>{f.read()}</style>",
#         unsafe_allow_html=True
#     )

# -------------------------
# Layout
# -------------------------

render_sidebar()

render_header()

render_chat()

render_input()