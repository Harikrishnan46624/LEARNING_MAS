from orchestration.agent_graph import graph
from memory.short_term_memory import add_message, get_memory, save_memory_to_json
from memory.mysql_memory import save_message
import uuid

session_id = str(uuid.uuid4())


def run_agent(query):

    print("\nSaving user message to memory")

    # Save to JSON memory
    add_message("user", query)

    # Save to MySQL
    save_message(session_id, "user", query)

    state = {
        "user_query": query,
        "chat_history": get_memory()["messages"]
    }

    result = graph.invoke(state)

    response = result["final_response"]

    # Save assistant response to JSON memory
    add_message("assistant", response)

    # Save assistant response to MySQL
    save_message(session_id, "assistant", response)

    return response


if __name__ == "__main__":

    while True:

        query = input("\nUser: ")

        response = run_agent(query)

        print("\nAI:", response)