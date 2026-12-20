import datetime

from src.domian.order import OrderDraft, OrderSummary
from src.domian.service.menu_service import calculate_cake_price


def update_order(existing_order: OrderDraft, new_order: OrderDraft) -> OrderDraft:
    if new_order is None:
        return OrderDraft()
    existing = existing_order.model_dump(exclude_none=True)
    new = new_order.model_dump(exclude_none=True)
    print("EXISTING:", existing)
    print("NEW:", new)
    return OrderDraft.model_validate({**existing, **new})


def is_order_complete(order: OrderDraft) -> bool:
    return all([
        order.pickup_date,
        order.pickup_time,
        order.servings,
        order.flavor,
        order.decoration
    ])


def detect_missing_fields(current_order: OrderDraft) -> list:
    none_fields = [k for k, v in current_order.model_dump().items() if v is None]
    return none_fields


def prepare_order_summary(order: OrderDraft) -> OrderSummary:
    return OrderSummary(order=order, pricing=calculate_cake_price(order.flavor, order.servings))


def format_order_summary(summary: OrderSummary) -> str:
    pickup_datetime = datetime.datetime.combine(summary.order.pickup_date, summary.order.pickup_time)
    return f"""
        Smak: {summary.order.flavor}
        Liczba porcji: {summary.order.servings}
        Termin odbioru: {pickup_datetime.strftime('%Y-%m-%d %H:%M:%S')}
        Dekoracja: {summary.order.decoration}
        Okazja: {summary.order.occasion if summary.order.occasion is not None else '-'}
        Dodatkowe życzenia: {summary.order.additional_info if summary.order.additional_info is not None else '-'}
        Cena podstawowa: {summary.pricing.total_price} {summary.pricing.currency}
    """
