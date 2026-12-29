"""The web page. Start it with: python -m streamlit run app.py"""
import os
import streamlit as st

st.set_page_config(page_title="Blue Lake assistant", page_icon="💬")
if "GEMINI_API_KEY" not in os.environ:  # online, the key is in the secrets of the host
    try:
        os.environ["GEMINI_API_KEY"] = st.secrets["GEMINI_API_KEY"]
    except (KeyError, FileNotFoundError):
        st.error("The key is missing. Look at the lab guide: Lab 2, step 2.")
        st.stop()

from assistant import MAX_LETTERS, answer  # after the key is there

st.title("💬 Blue Lake assistant")
st.caption("An AI answers here, and it can make mistakes. Don't write private information. The company is made up.")
chat = st.session_state.setdefault("chat", [])
times = st.session_state.setdefault("times", [])
for role, text in chat:
    st.chat_message(role).write(text)
if question := st.chat_input("Your question about holidays, travel or laptops", max_chars=MAX_LETTERS):
    st.chat_message("user").write(question)
    with st.spinner("One moment …"):
        text = answer(question, times)
    st.chat_message("assistant").write(text)
    chat += [("user", question), ("assistant", text)]
