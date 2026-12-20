from typing import Annotated

from langgraph.graph import MessagesState

from src.domian.order import OrderDraft
from src.domian.service.order_service import update_order


class AssistantState(MessagesState):
    current_order: Annotated[OrderDraft, update_order]
    order_state: []