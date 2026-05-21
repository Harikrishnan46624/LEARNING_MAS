from memory.chroma_store import retriever

def research_agent(state):

    print("\n==============================")
    print("RESEARCH AGENT STARTED")
    print("==============================")

    print("\nSearching knowledge base for:")
    print(state["user_query"])

    docs = retriever.invoke(state["user_query"])

    context = "\n".join([d.page_content for d in docs])

    print("\nRetrieved Documents:")
    print("----------------------------------")
    print(context)
    print("----------------------------------")

    print("\nRESEARCH AGENT FINISHED")

    return {"research_data": context}