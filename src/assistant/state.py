from typing import Annotated
from uuid import UUID

from langgraph.graph import MessagesState

from src.models.order import OrderDraft, OrderState, OrderSummary
from src.service.order_service import update_order_draft


class AssistantState(MessagesState):
    current_order: Annotated[OrderDraft, update_order_draft]
    order_summary: OrderSummary|None
    order_state: OrderState
    submitted_order_id: UUID | None