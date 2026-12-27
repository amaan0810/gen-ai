

import streamlit as st
from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain_core.messages import AIMessage, HumanMessage, SystemMessage

load_dotenv()

model = init_chat_model("groq:openai/gpt-oss-120b")

modes = {
    "Angry Bot": "You are an angry AI agent. You respond aggressively and impatiently.",
    "Funny Bot": "You are a very funny AI agent. You respond with humor and jokes.",
    "Sad Bot": "You are a very sad AI agent. You respond in a depressed and emotional tone.",
}

st.title("My Chatbot")
choice = st.selectbox("Choose your bot", list(modes))

# Start a new chat the first time, or when the bot changes
if st.session_state.get("bot") != choice:
    st.session_state.bot = choice
    st.session_state.messages = [SystemMessage(modes[choice])]

# Show the old messages (skip the system message)
for msg in st.session_state.messages[1:]:
    role = "user" if isinstance(msg, HumanMessage) else "assistant"
    st.chat_message(role).write(msg.text)

# Get a new message and reply
prompt = st.chat_input("Type your message")
if prompt:
    st.chat_message("user").write(prompt)
    st.session_state.messages.append(HumanMessage(prompt))

    response = model.invoke(st.session_state.messages)

    st.session_state.messages.append(AIMessage(response.text))
    st.chat_message("assistant").write(response.text)