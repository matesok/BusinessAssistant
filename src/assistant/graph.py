from typing import Literal

from langchain_core.messages import ToolMessage
from langgraph.checkpoint.sqlite import SqliteSaver
from langgraph.constants import START, END
from langgraph.graph import StateGraph
from langgraph.prebuilt import ToolNode, tools_condition

from src.ai.tools.tools import tools
from src.assistant.nodes import *

def route_after_tools(state) -> Literal["chatbot", END]:
    for msg in reversed(state["messages"]):
        if not isinstance(msg, ToolMessage):
            break
        if msg.name == "prepare_order_summary_tool":
            return END
    return "chatbot"

def get_graph(checkpointer):
    builder = StateGraph(AssistantState)

    builder.add_node("chatbot", chatbot_node)
    builder.add_node("tools", ToolNode(tools=tools()))

    builder.add_edge(START, "chatbot")

    builder.add_conditional_edges(
        "chatbot",
        tools_condition,
        {
            "tools": "tools",
            END: END
        }
    )
    builder.add_edge("tools", "chatbot")
    # builder.add_conditional_edges(
    #     "tools",
    #     route_after_tools,
    #     {
    #         "chatbot": "chatbot",
    #         END: END
    #     }
    # )


    graph = builder.compile(checkpointer=checkpointer)

    # Viewa
    graph.get_graph().draw_mermaid_png(output_file_path="graph.png")
    return graph
