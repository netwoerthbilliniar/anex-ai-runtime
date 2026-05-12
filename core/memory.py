import json
import os

MEMORY_FILE = "memory.json"

# 🔹 SAVE MEMORY
def save_memory(user, ai):

    data = []

    if os.path.exists(MEMORY_FILE):
        with open(MEMORY_FILE, "r") as f:
            try:
                data = json.load(f)
            except:
                data = []

    data.append({
        "user": user,
        "ai": ai
    })

    # Keep only latest 30 chats
    data = data[-30:]

    with open(MEMORY_FILE, "w") as f:
        json.dump(data, f, indent=4)


# 🔹 LOAD MEMORY
def load_memory():

    if not os.path.exists(MEMORY_FILE):
        return []

    with open(MEMORY_FILE, "r") as f:
        try:
            return json.load(f)
        except:
            return []


# 🔹 RECENT MEMORY
def get_recent_memory(limit=5):

    memories = load_memory()

    recent = memories[-limit:]

    text = ""

    for m in recent:
        text += f"User: {m['user']}\n"
        text += f"AI: {m['ai']}\n\n"

    return text