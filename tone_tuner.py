import streamlit as st
import openai

# Load API key from Streamlit secrets
openai.api_key = st.secrets["openai_api_key"]

# Create OpenAI client
client = openai.OpenAI(api_key=openai.api_key)

st.title("🎭 AI Tone Tuner")
st.write("Rewrite your messages with the tone you want!")

message = st.text_area("✉️ Enter your message:")
tone = st.selectbox("🎯 Select a tone:", ["Friendly", "Professional", "Assertive", "Apologetic", "Flirty"])

if st.button("🔁 Rewrite Message"):
    if not openai.api_key:
        st.warning("Please add your OpenAI API key.")
    elif message.strip() == "":
        st.warning("Please enter a message first.")
    else:
        prompt = f"Rewrite the following message in a {tone.lower()} tone:\n\n\"{message}\""

        try:
            response = client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[{"role": "user", "content": prompt}],
                temperature=0.7
            )

            rewritten = response.choices[0].message.content
            st.subheader("📝 Rewritten Message:")
            st.write(rewritten)

        except Exception as e:
            st.error(f"Error: {e}")
