import streamlit as st
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.messages import HumanMessage, AIMessage, SystemMessage

load_dotenv()

model = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")

# List with the three system messages: 1-Angry, 2-Helpful (default), 3-Funny
system_messages = [
    SystemMessage(content="You are an angry AI assistant. Reply in a grumpy, frustrated tone while still answering."),
    SystemMessage(content="You are a helpful AI assistant."),
    SystemMessage(content="You are a funny AI assistant. Reply with humor and witty jokes."),
]

mode_labels = ["1 - Angry", "2 - Helpful (Default)", "3 - Funny"]
DEFAULT_MODE_INDEX = 1

st.title("AI Chatbot")

# Initialize session state
if "mode_chosen" not in st.session_state:
    st.session_state.mode_chosen = False

if "mode_index" not in st.session_state:
    st.session_state.mode_index = DEFAULT_MODE_INDEX

if "messages" not in st.session_state:
    st.session_state.messages = [system_messages[DEFAULT_MODE_INDEX]]

# Ask the user to pick a mode (or skip for default) before starting
if not st.session_state.mode_chosen:
    choice = st.radio(
        "Choose a chatbot mode:",
        mode_labels,
        index=DEFAULT_MODE_INDEX,
    )

    col1, col2 = st.columns(2)
    with col1:
        if st.button("Confirm"):
            selected_index = mode_labels.index(choice)
            st.session_state.mode_index = selected_index
            st.session_state.messages[0] = system_messages[selected_index]
            st.session_state.mode_chosen = True
            st.rerun()
    with col2:
        if st.button("Skip (Use Default)"):
            st.session_state.mode_index = DEFAULT_MODE_INDEX
            st.session_state.messages[0] = system_messages[DEFAULT_MODE_INDEX]
            st.session_state.mode_chosen = True
            st.rerun()

else:
    # Allow changing the mode at any time during the chat
    current_mode = st.selectbox(
        "Current Mode",
        mode_labels,
        index=st.session_state.mode_index,
    )
    new_index = mode_labels.index(current_mode)
    if new_index != st.session_state.mode_index:
        st.session_state.mode_index = new_index
        st.session_state.messages[0] = system_messages[new_index]

    # Display chat history (excluding the SystemMessage)
    for msg in st.session_state.messages:
        if isinstance(msg, HumanMessage):
            with st.chat_message("user"):
                st.write(msg.content)
        elif isinstance(msg, AIMessage):
            with st.chat_message("assistant"):
                st.write(msg.content)

    # Handle new user input
    prompt = st.chat_input("Write here")
    if prompt:
        st.session_state.messages.append(HumanMessage(content=prompt))
        with st.chat_message("user"):
            st.write(prompt)

        response = model.invoke(st.session_state.messages)

        if isinstance(response.content, str):
            text = response.content
        else:
            text = "".join(
                item["text"]
                for item in response.content
                if isinstance(item, dict) and item.get("type") == "text"
            )

        st.session_state.messages.append(AIMessage(content=text))
        with st.chat_message("assistant"):
            st.write(text)