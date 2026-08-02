import streamlit as st

from utils.api import chat


def render_input():

    # Create session_id once
    if "session_id" not in st.session_state:
        st.session_state.session_id = "default"

    prompt = st.chat_input("Ask ConverseAI anything...")

    if prompt:

        # Show user message
        st.session_state.messages.append(
            {
                "role": "user",
                "content": prompt
            }
        )

        # Call backend
        answer = chat(
            message=prompt,
            session_id=st.session_state.session_id
        )

        # Show AI message
        st.session_state.messages.append(
            {
                "role": "assistant",
                "content": answer
            }
        )

        st.rerun()