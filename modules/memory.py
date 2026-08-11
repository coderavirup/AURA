import json
import os


MEMORY_FILE = "memory.json"


def load_memory():

    if not os.path.exists(MEMORY_FILE):
        return []

    try:
        with open(MEMORY_FILE, "r", encoding="utf-8") as file:
            return json.load(file)

    except:
        return []


history = load_memory()


def add(role, message):

    history.append({
        "role": role,
        "text": message
    })

    with open(MEMORY_FILE, "w", encoding="utf-8") as file:
        json.dump(history, file, indent=4, ensure_ascii=False)


def get_history():

    text = ""

    for item in history:
        text += f"{item['role']}: {item['text']}\n"

    return text