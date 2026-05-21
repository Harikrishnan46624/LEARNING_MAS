from langchain_core.prompts import ChatPromptTemplate
from orchestration.llm import llm

prompt = ChatPromptTemplate.from_template("""

User Question:
{query}

Research Data:
{research}

Tool Results:
{tool}

Write a detailed and correct response.

""")

def writer_agent(state):

    print("\n==============================")
    print("WRITER AGENT STARTED")
    print("==============================")

    print("\nGenerating response using:")

    print("\nUser Query:")
    print(state["user_query"])

    print("\nResearch Data:")
    print(state["research_data"][:500])  # limit output

    print("\nTool Results:")
    print(state["tool_output"])

    result = llm.invoke(prompt.format(
        query=state["user_query"],
        research=state["research_data"],
        tool=state["tool_output"]
    ))

    print("\nDraft Response Generated:")
    print("----------------------------------")
    print(result.content)
    print("----------------------------------")

    print("\nWRITER AGENT FINISHED")

    return {"draft_response": result.content}