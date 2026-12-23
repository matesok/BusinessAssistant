from fastapi import FastAPI

from src.api.chat import router
from src.api.webhook import webhook

# from langchain_core.runnables import RunnableConfig
# from langgraph.checkpoint.sqlite import SqliteSaver
#
# from src.assistant.graph import get_graph
# from src.models.order import OrderDraft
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
app.include_router(router)
app.include_router(webhook)