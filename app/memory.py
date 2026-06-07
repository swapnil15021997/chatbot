store = {}

def save_history(session_id, history):
    store[session_id] = history

def load_history(session_id):
    return store.get(session_id)