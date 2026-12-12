import streamlit as st
from groq import Groq

st.title(":rainbow[Chat with AI]")

API_KEY = st.secrets.get("AI_API_KEY")

if not API_KEY:
    st.warning("AI_API_KEY is not configured in secrets.")
    st.stop()

if "messages" not in st.session_state:
    st.session_state.messages = []
    
for message in st.session_state.messages:
    st.chat_message(message["role"]).write(message["content"])
client = Groq(api_key=API_KEY)

prompt = st.chat_input("Enter your prompt here... ")
if prompt:
    st.chat_message("user").write(prompt)
    st.session_state.messages.append({"role": "user","content": prompt})

    completion = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[{"role": "user","content": prompt}]
    )
    reply = completion.choices[0].message.content
    st.session_state.messages.append({"role": "assistant","content": reply})
    st.chat_message("assistant").write(reply)
