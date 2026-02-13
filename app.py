
import streamlit as st
import google.generativeai as genai
import os

st.set_page_config(page_title="Google Cloud Supercomputer", page_icon="☁️")

st.title("☁️ Google Cloud Supercomputer Interface")
st.markdown("Verbind direct met Google's Gemini Pro modellen via deze interface.")

# --- Instellingen ---
with st.sidebar:
    st.header("🔑 Toegang")
    google_api_key = st.text_input("Google API Key", type="password")
    st.caption("[Haal hier je gratis sleutel](https://aistudio.google.com/app/apikey)")
    st.divider()
    creativity = st.slider("Creativiteit", 0.0, 1.0, 0.2)

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("Stel je vraag..."):
    if not google_api_key:
        st.error("⚠️ Voer eerst je Google API Key in aan de linkerkant.")
        st.stop()

    st.chat_message("user").write(prompt)
    st.session_state.messages.append({"role": "user", "content": prompt})

    genai.configure(api_key=google_api_key)
    model = genai.GenerativeModel('gemini-pro')
    
    with st.chat_message("assistant"):
        with st.spinner("Verbinden met Google Datacenters..."):
            try:
                response = model.generate_content(
                    prompt,
                    generation_config=genai.types.GenerationConfig(temperature=creativity)
                )
                st.markdown(response.text)
                st.session_state.messages.append({"role": "assistant", "content": response.text})
            except Exception as e:
                st.error(f"Foutmelding: {e}")
