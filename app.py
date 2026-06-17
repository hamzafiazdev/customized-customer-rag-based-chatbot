import streamlit as st

from rag import ask_question

st.set_page_config(
    page_title="Store Chatbot"
)

st.title("🛒 Store Assistant")

question = st.chat_input(
    "Ask anything about products..."
)

if question:

    st.chat_message("user").write(
        question
    )

    answer = ask_question(question)

    st.chat_message("assistant").write(
        answer
    )