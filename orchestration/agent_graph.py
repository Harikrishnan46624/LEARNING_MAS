from langgraph.graph import StateGraph
from typing import TypedDict

from agents.planner_agent import planner_agent
from agents.research_agent import research_agent
from agents.tool_agent import tool_agent
from agents.writer_agent import writer_agent
from agents.reflection_agent import reflection_agent


class AgentState(TypedDict):

    user_query:str
    plan:str
    research_data:str
    tool_output:str
    draft_response:str
    final_response:str


workflow = StateGraph(AgentState)

workflow.add_node("planner",planner_agent)
workflow.add_node("research",research_agent)
workflow.add_node("tool",tool_agent)
workflow.add_node("writer",writer_agent)
workflow.add_node("reflection",reflection_agent)

workflow.set_entry_point("planner")

workflow.add_edge("planner","research")
workflow.add_edge("research","tool")
workflow.add_edge("tool","writer")
workflow.add_edge("writer","reflection")

workflow.set_finish_point("reflection")

graph = workflow.compile()