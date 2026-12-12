
import streamlit as st
import sys
import os

# Allow Python to access the src folder
sys.path.append(os.path.join(os.path.dirname(__file__), "src"))

from rag_pipeline import rag_pipeline

# Page settings
st.set_page_config(
    page_title="PM-KISAN RAG Assistant",
    page_icon="🌾",
    layout="centered"
)

# Title
st.title("🌾 PM-KISAN Scheme Assistant")
st.write("Ask questions about the PM-KISAN government scheme.")

# Store chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

# User input
question = st.chat_input("Ask your question about PM-KISAN...")

if question:

    # Display user question
    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):
        st.write(question)

    # Generate answer
    with st.chat_message("assistant"):
        with st.spinner("Searching the PM-KISAN document..."):
            try:
                answer = rag_pipeline(question)
                st.write(answer)

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer
                })

            except Exception as e:
                st.error(f"Error: {e}")
