
import streamlit as st
import anthropic

st.title("CyberShield AI - Claude API Test")

try:
    client = anthropic.Anthropic(
        api_key=st.secrets["ANTHROPIC_API_KEY"]
    )

    with st.spinner("Connecting to Claude..."):
        response = client.messages.create(
            model="claude-haiku-4-5-20251001",
            max_tokens=100,
            messages=[
                {
                    "role": "user",
                    "content": "Reply with: CyberShield AI connected successfully!"
                }
            ]
        )

    st.success("Claude API connected successfully!")
    st.write(response.content[0].text)

except Exception as e:
    st.error("Connection failed.")
    st.write(str(e))
