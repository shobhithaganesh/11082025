import streamlit as st
import requests

st.title("🎭 AI Tone Tuner (Offline LLM)")
st.write("Rewrite your messages with a different tone using a local AI model.")

message = st.text_area("✉️ Enter your message:")
tone = st.selectbox("🎯 Select a tone:", ["Friendly", "Professional", "Assertive", "Apologetic", "Flirty"])

if st.button("🔁 Rewrite Message"):
    if message.strip() == "":
        st.warning("Please enter a message first.")
    else:
        prompt = f"Rewrite the following message in a {tone.lower()} tone:\n\n\"{message}\""

        try:
            response = requests.post(
                "http://localhost:1234/v1/chat/completions",
                headers={"Content-Type": "application/json"},
                json={
                    "model": "local-model",
                    "messages": [{"role": "user", "content": prompt}],
                    "temperature": 0.7,
                    "max_tokens": 400
                }
            )
            data = response.json()
            rewritten = data['choices'][0]['message']['content']
            st.subheader("📝 Rewritten Message:")
            st.write(rewritten)

        except Exception as e:
            st.error(f"Error: {e}")
