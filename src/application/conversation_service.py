from langchain_core.messages import HumanMessage
from langchain_core.runnables import RunnableConfig
from langgraph.checkpoint.sqlite import SqliteSaver

from src.assistant.graph import get_graph
from src.domian.order import OrderDraft
from src.infrastructure.db import get_connection


def invoke_chat(session_id: str, message: str) -> str:
    config: RunnableConfig = {"configurable": {"thread_id": session_id}}
    with get_connection() as connection:
        checkpointer = SqliteSaver(connection)
        graph = get_graph(checkpointer)
        result = graph.invoke(
            {
                "messages": [HumanMessage(message)],
                "current_order": OrderDraft()
            },
            config=config
        )

        return result['messages'][-1].content
