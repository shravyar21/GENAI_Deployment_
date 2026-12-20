import streamlit as st
from groq import Groq

# Page configuration
st.set_page_config(
    page_title="GenAI Chat Assistant",
    page_icon="🤖",
    layout="centered"
)

# Application title
st.title("🤖 GenAI Chat Assistant")

st.write("Welcome! Ask me anything and get AI-generated responses.")

# Get Groq API key from Streamlit secrets
try:
    api_key = st.secrets["groq"]["api_key"]
except Exception:
    st.error("Groq API key is not configured.")
    st.stop()

# Initialize Groq client
client = Groq(api_key=api_key)

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# User input
user_input = st.chat_input("Enter your question here...")

if user_input:

    st.session_state.messages.append(
        {"role": "user", "content": user_input}
    )

    with st.chat_message("user"):
        st.markdown(user_input)

    with st.chat_message("assistant"):

        with st.spinner("Thinking..."):

            try:
                messages = [
                    {
                        "role": "system",
                        "content": "You are a helpful AI assistant. Give clear, accurate and simple answers."
                    }
                ]

                messages.extend(st.session_state.messages)

                response = client.chat.completions.create(
                    model="openai/gpt-oss-120b",
                    messages=messages,
                    max_completion_tokens=1024
                )

                answer = response.choices[0].message.content

                st.markdown(answer)

                st.session_state.messages.append(
                    {"role": "assistant", "content": answer}
                )

            except Exception as e:
                st.error(f"Error generating response: {e}")

# Clear chat button
if st.button("Clear Chat"):
    st.session_state.messages = []
    st.rerun()
