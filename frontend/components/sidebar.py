import streamlit as st

from utils.api import get_sessions


def render_sidebar():

    with st.sidebar:

        st.markdown(
            """
            <style>
            section[data-testid="stSidebar"] button {
                transition: all 0.2s ease;
                border-radius: 8px;
            }
            section[data-testid="stSidebar"] button:hover {
                transform: translateX(4px);
                border-color: #0072ff;
                color: #0072ff;
            }
            section[data-testid="stSidebar"] button:active {
                transform: scale(0.97);
            }
            </style>
            """,
            unsafe_allow_html=True
        )

        st.title("🤖 ConverseAI")

        st.divider()

        if st.button(
            "➕ New Chat",
            use_container_width=True
        ):
            import uuid

            st.session_state.session_id = str(uuid.uuid4())
            st.session_state.messages = []
            st.rerun()

        st.divider()

        st.write("### Chat History")

        sessions = get_sessions()

        if not sessions:
            st.info("No Chats Yet")
            return

        for session in sessions:
            if st.button(
                session["title"],
                key=session["session_id"],
                use_container_width=True
            ):
                st.session_state.session_id = session["session_id"]
                st.rerun()