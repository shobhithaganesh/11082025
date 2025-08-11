import streamlit as st
import requests


# 🧠 Function to generate tone-adjusted text using Ollama
def ask_ollama(prompt):
    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "mistral",  # You can change this to llama3, gemma, etc.
            "prompt": prompt,
            "stream": False
        }
    )
    if response.status_code == 200:
        return response.json()["response"]
    else:
        return "Error: Could not get response from Ollama."


# 🌐 Streamlit UI
st.title("📝 AI Tone Tuner")
st.markdown("Even Shakespeare had off days, good thing I don’t!")

user_input = st.text_area("Enter your message:")
tone = st.selectbox("Choose the tone:", ["Friendly", "Professional", "Apologetic", "Assertive", "Flirty"])

if st.button("Rewrite Message"):
    if user_input:
        # 💡 Construct prompt for the model
        full_prompt = f"Rewrite the following message in a {tone} tone:\n\n\"{user_input}\""

        result = ask_ollama(full_prompt)
        st.markdown("### ✨ Rewritten Message:")
        st.write(result)
    else:
        st.warning("Please enter a message first.")
