import requests

API_URL = "http://127.0.0.1:8000/chat"


def chat(message, session_id="default"):
    payload = {
        "session_id": session_id,
        "message": message,
    }

    response = requests.post(API_URL, json=payload, timeout=120)

    print("Status:", response.status_code)
    print("Body:", response.text)

    response.raise_for_status()

    return response.json()["response"]


# -----------------------------
# Chat History APIs
# -----------------------------

def get_sessions():
    response = requests.get("http://127.0.0.1:8000/sessions")
    response.raise_for_status()
    return response.json()["sessions"]

def get_chat(session_id):
    response = requests.get(f"http://127.0.0.1:8000/chat/{session_id}")
    response.raise_for_status()
    return response.json()["messages"]