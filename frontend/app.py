import streamlit as st
import requests
import time

BACKEND_URL = "http://localhost:8000/chat"

st.title("FAQ Chatbot")

if "history" not in st.session_state:
    st.session_state.history = []

st.write("Ask me questions about office hours, location, or contact info!")

user_input = st.text_input("Your message:", "")

if st.button("Send") and user_input.strip():
    with st.spinner("Waiting for reply...."):
        try: 
            response = requests.post(
                BACKEND_URL, json={"message": user_input},timeout=10
            )

            if response.status_code == 200:
                reply = response.json().get("reply", "")
                
                st.session_state.history.append(("user", user_input))
                st.session_state.history.append(("bot", reply))
            else:
                st.error(f"Error: {response.status_code} {response.text}")
        except Exception as e:
            st.error(f"Request failed: {e}")

if st.session_state.history:
    st.write("## Conversation")
    for who, msg in st.session_state.history:
        if who=="user":
            st.markdown(f"**You: {msg}")
        else: 
            st.markdown(f"**Bot: {msg}")