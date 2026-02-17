import json
import os

FILE_NAME = "chat_data.json"
chat_sessions = {}

if os.path.exists(FILE_NAME):
    try:
        with open(FILE_NAME, "r") as f:
            content = f.read().strip()
            if content:
                chat_sessions = json.loads(content)
            else:
                chat_sessions = {}
    except Exception:
        chat_sessions = {}


def save_to_file():
    with open(FILE_NAME, "w") as f:
        json.dump(chat_sessions, f, indent=4)


def get_history(session_id: str):
    if session_id not in chat_sessions:
        chat_sessions[session_id] = []
        save_to_file()
    return chat_sessions[session_id]


def add_message(session_id: str, role: str, content: str):
    chat_sessions[session_id].append({
        "role": role,
        "content": content
    })
    save_to_file()
