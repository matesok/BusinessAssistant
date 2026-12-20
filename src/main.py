from fastapi import FastAPI

from src.api.chat import chat
from src.api.webhook import webhook

# from langchain_core.runnables import RunnableConfig
# from langgraph.checkpoint.sqlite import SqliteSaver
#
# from src.assistant.graph import get_graph
# from src.domian.order import OrderDraft
# from src.infrastructure.db import get_connection

# with get_connection() as connection:
#     checkpointer = SqliteSaver(connection)
#     graph = get_graph(checkpointer)
#     graph.invoke(
#         {
#             "messages": [],
#             "current_order": OrderDraft()
#         },
#         config=config
#     )

app = FastAPI()
app.include_router(chat)
app.include_router(webhook)