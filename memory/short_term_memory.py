import json

memory_store = {
    "messages": []
}


def add_message(role: str, content: str):
    """Add a message to the conversation memory."""
    memory_store["messages"].append({
        "role": role,
        "content": content
    })


def get_memory():
    """Return conversation history."""
    return memory_store


def clear_memory():
    """Reset conversation memory."""
    memory_store["messages"] = []


def save_memory_to_json(file_path="memory/session_memory.json"):
    """Persist memory to a JSON file."""
    with open(file_path, "w") as f:
        json.dump(memory_store, f, indent=4)


def load_memory_from_json(file_path="memory/session_memory.json"):
    """Load memory from JSON file."""
    global memory_store
    try:
        with open(file_path, "r") as f:
            memory_store = json.load(f)
    except FileNotFoundError:
        memory_store = {"messages": []}