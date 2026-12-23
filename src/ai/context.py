import datetime
from zoneinfo import ZoneInfo

from src.models.order import OrderDraft
from src.service.order_service import is_order_draft_complete, detect_missing_fields


def build_context(order: OrderDraft) -> dict:
    return {
        "runtime_context": build_runtime_context(),
        "order_context": build_order_context(order),
    }


def build_order_context(order: OrderDraft):
    if not order.model_dump(exclude_none=True):
        return f"""
        ORDER CONTEXT:
            Active order: false
        """
    elif not is_order_draft_complete(order):
        missing_fields = "\n".join(
            f"- {field}" for field in detect_missing_fields(order)
        )
        return f"""
        ORDER CONTEXT:
        Active order: true
        Order complete: false
        Current order: {order.model_dump_json(indent=4)}
        Missing fields:
       {missing_fields}
        """
    else:
        return f"""
        ORDER CONTEXT:
        Active order: true
        Order complete: true
        Current order: {order.model_dump_json(indent=4)}
        Missing fields: None
        """


def build_runtime_context():
    now = datetime.datetime.now(tz=ZoneInfo("Europe/Warsaw"))
    return f"""
    RUNTIME CONTEXT:
    Current date: {now.date().isoformat()}
    Current time: {now.strftime('%H:%M:%S')}
    Day of week: {now.strftime("%A")}
    Timezone: Europe/Warsaw
    """
