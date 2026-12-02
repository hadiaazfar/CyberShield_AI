
import streamlit as st
from groq import Groq

st.set_page_config(
    page_title="CyberShield AI - Groq Test",
    page_icon="🛡️"
)

st.title("🛡️ CyberShield AI")
st.subheader("Groq AI Connection Test")

try:
    client = Groq(
        api_key=st.secrets["GROQ_API_KEY"]
    )

    with st.spinner("Connecting to Groq AI..."):
        response = client.chat.completions.create(
            model="openai/gpt-oss-20b",
            messages=[
                {
                    "role": "user",
                    "content": "Explain three common SMS scams in simple language."
                }
            ],
            max_tokens=300
        )

    st.success("Groq AI connected successfully!")

    st.markdown("### AI Response")
    st.write(response.choices[0].message.content)

except Exception as e:
    st.error("Connection failed.")
    st.code(str(e))
