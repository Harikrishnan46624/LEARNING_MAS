from langchain_core.prompts import ChatPromptTemplate
from orchestration.llm import llm

prompt = ChatPromptTemplate.from_template("""

You are an AI system planner.

Break the user query into clear steps.

Query:
{query}

Return numbered plan.
""")

def planner_agent(state):

    print("\n==============================")
    print("PLANNER AGENT STARTED")
    print("==============================")

    print("\nUser Query:")
    print(state["user_query"])

    plan = llm.invoke(
        prompt.format(query=state["user_query"])
    )

    print("\nGenerated Plan:")
    print(plan.content)

    print("\nPLANNER AGENT FINISHED")

    return {"plan": plan.content}