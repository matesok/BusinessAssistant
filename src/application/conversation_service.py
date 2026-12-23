import os

from dotenv import load_dotenv
from langchain_core.messages import HumanMessage
from langchain_core.runnables import RunnableConfig
from langgraph.checkpoint.postgres import PostgresSaver

from src.assistant.graph import get_graph
from src.models.order import OrderDraft

load_dotenv()
DB_URI = os.getenv("DATABASE_URL")


def invoke_chat(session_id: str, message: str) -> str:
    config: RunnableConfig = {"configurable": {"thread_id": session_id}}
    with PostgresSaver.from_conn_string(DB_URI) as checkpointer:
        checkpointer.setup()
        graph = get_graph(checkpointer)
        result = graph.invoke(
            {
                "messages": [HumanMessage(message)],
                "current_order": OrderDraft()
            },
            config=config
        )

        return result['messages'][-1].content
