from langchain.agents import create_agent
from orchestration.llm import llm

from tools.sql_tool import query_database
from tools.search_tool import web_search
from tools.python_tool import run_python


tools = [
    query_database,
    web_search,
    run_python
]

agent = create_agent(
    model=llm,
    tools=tools,
    system_prompt="You are an AI assistant that can use tools like SQL, web search and Python."
)

def tool_agent(state):

    print("\n==============================")
    print("TOOL AGENT STARTED")
    print("==============================")

    print("\nChecking if tools are needed for:")
    print(state["user_query"])

    result = agent.invoke({
        "messages": [
            {"role": "user", "content": state["user_query"]}
        ]
    })

    tool_output = result["messages"][-1].content

    print("\nTool Agent Output:")
    print("----------------------------------")
    print(tool_output)
    print("----------------------------------")

    print("\nTOOL AGENT FINISHED")

    return {"tool_output": tool_output}