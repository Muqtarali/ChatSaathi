# ChatSaathi

ChatSaathi is a simple Streamlit chatbot powered by a Groq chat model and a
LangGraph conversation graph.

## Requirements

- Python 3.10 or newer
- A Groq API key

## Setup on Windows

Open PowerShell in the project folder and create a virtual environment:

```powershell
py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Create a `.env` file in the project folder and add your Groq API key:

```text
GROQ_API_KEY=your_groq_api_key
```

Do not commit `.env` or share your API key.

## Run the app

```powershell
streamlit run .\frountend.py
```

Streamlit prints the local URL in the terminal, usually
`http://localhost:8501`.

## Conversation state

The app uses LangGraph's in-memory checkpointer and a single thread ID. Chat
state is temporary and is lost when the app process stops. The current
interface does not yet support selecting and reopening multiple conversations.
