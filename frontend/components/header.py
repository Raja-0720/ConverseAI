# # import streamlit as st


# # def render_header():
# #     st.markdown(
# #         """
# #         <div class="header">
# #             <h1>🤖 ConverseAI</h1>
# #             <h1>Let's Start</h1>
# #             <p>Agentic AI Assistant powered by LangGraph</p>
# #         </div>
# #         """,
# #         unsafe_allow_html=True
# #     )


# import streamlit as st

# def render_header():
#     st.markdown(
#         """
#         <style>
#         .header h1:first-of-type {
#             background: linear-gradient(90deg, #00c6ff, #0072ff, #00c6ff);
#             background-size: 200% auto;
#             -webkit-background-clip: text;
#             -webkit-text-fill-color: transparent;
#             background-clip: text;
#             animation: shine 3s linear infinite;
#         }
#         .header h1:nth-of-type(2) {
#             color: black;
#             font-style: italic;
#         }
#         .header p {
#             color: #ff1a1a;
#             text-shadow: 0 0 5px #ff4d4d, 0 0 10px #ff1a1a, 0 0 15px #ff0000;
#         }
#         @keyframes shine {
#             to { background-position: 200% center; }
#         }
#         </style>
#         <div class="header">
#             <h1>🤖 ConverseAI</h1>
#             <h1>Let's Start</h1>
#             <p>Agentic AI Assistant powered by LangGraph</p>
#         </div>
#         """,
#         unsafe_allow_html=True
#     )

import streamlit as st

def render_header():
    st.markdown(
        """
        <style>
        .header {
            display: flex;
            flex-direction: column;
            align-items: center;
            text-align: center;
            padding: 2rem 0;
        }
        .title-shine {
            background: linear-gradient(90deg, #00c6ff, #0072ff, #00e5ff, #0072ff, #00c6ff);
            background-size: 300% auto;
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            background-clip: text;
            animation: shine 4s linear infinite;
            transition: transform 0.3s ease;
            cursor: default;
        }
        .title-shine:hover {
            transform: scale(1.05);
        }
        .subtitle-black {
            color: black;
            font-style: italic;
            transition: opacity 0.3s ease;
        }
        .subtitle-black:hover {
            opacity: 0.7;
        }
        .desc-red {
            color: #ff1a1a;
            text-shadow: 0 0 3px #ff4d4d, 0 0 7px #ff1a1a, 0 0 12px #ff0000;
            animation: pulse 2s ease-in-out infinite;
        }
        @keyframes shine {
            to { background-position: 300% center; }
        }
        @keyframes pulse {
            0%, 100% { opacity: 1; }
            50% { opacity: 0.6; }
        }
        </style>
        <div class="header">
            <h1 class="title-shine">🤖 ConverseAI</h1>
            <h3 class="subtitle-black">Let's Start</h2>
            <h3 class="desc-red">How can I help today?</h3>
        </div>
        """,
        unsafe_allow_html=True
    )