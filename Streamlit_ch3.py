import streamlit as st
from google import genai

client = genai.Client(api_key=st.secrets["GEMINI_API_KEY"])

st.title("NAITIK GPT")

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

Enter_Your_Message = st.chat_input("Enter your post topic:")

if Enter_Your_Message:
    st.session_state.messages.append({
        "role": "user",
        "content": Enter_Your_Message
    })

    with st.chat_message("user"):
        st.write(Enter_Your_Message)

    response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents=f"""
    You are a professional social media content writer.

    Write a high-quality post on this topic:
    {Enter_Your_Message}

    Requirements:
    - Write in simple, engaging language
    - Start with a strong hook
    - Use short paragraphs
    - Add useful points
    - End with a clear call to action
    - Add 5 relevant hashtags
    """
    )

    ai_reply = response.text

    st.session_state.messages.append({
        "role": "assistant",
        "content": ai_reply
    })

    with st.chat_message("assistant"):
        st.write(ai_reply)