# AI Chatbot (LangChain + Streamlit)

A minimal multi-turn AI chatbot built with **Streamlit**, **LangChain**, and **Google Gemini** (`gemini-3.5-flash-lite`). It maintains conversation history using LangChain message roles and lets users switch between three assistant personas.

## Features

- **Role-Based Conversation Memory:** Tracks full chat history across turns using `SystemMessage`, `HumanMessage`, and `AIMessage` stored in `st.session_state`.
- **Three Selectable Modes:**
  1. **Angry** – Grumpy, frustrated tone while still answering.
  2. **Helpful (Default)** – Standard helpful assistant.
  3. **Funny** – Responds with humor and witty jokes.
- **Skip-to-Default Startup:** Choose a mode before chatting or click **Skip (Use Default)** to launch directly in Helpful mode.
- **Live Mode Switching:** Change the assistant's persona anytime during the chat using the mode selector without clearing your conversation history.

## Tech Stack

- **Python**
- **Streamlit** – Chat interface and session state management
- **LangChain (`langchain`, `langchain-google-genai`)** – Message schema and Gemini integration
- **python-dotenv** – Environment variable management

## Project Structure

```text
.
├── streamlitUI.py
├── .env
└── README.md