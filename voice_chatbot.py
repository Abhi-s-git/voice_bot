import streamlit as st
from groq import Groq
from gtts import gTTS
import os
from dotenv import load_dotenv

load_dotenv()
groq_api_key = os.getenv("GROQ_API_KEY")

client = Groq(api_key=groq_api_key) 

st.set_page_config(page_title="AI Chatbot", layout="centered")
st.title(" Custom Voice Chatbot")
# Conversation history in session state
if "messages" not in st.session_state:
    st.session_state.messages = []

user_input = st.text_input("You:", "")

if st.button("Send") and user_input:
    st.session_state.messages.append({"role": "user", "content": user_input})

    chat_completion = client.chat.completions.create(
        model="llama-3.3-70b-versatile",  # pick available Groq model
        messages=st.session_state.messages
    )

    reply = chat_completion.choices[0].message.content


    st.session_state.messages.append({"role": "assistant", "content": reply})

    tts = gTTS(reply)
    tts.save("reply.mp3")
    audio_file = open("reply.mp3", "rb")
    st.audio(audio_file.read(), format="audio/mp3")

for msg in st.session_state.messages:
    if msg["role"] == "user":
        st.write(f"🧑 You: {msg['content']}")
    else:
        st.write(f"🤖 Bot: {msg['content']}")