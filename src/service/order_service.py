import datetime
from uuid import UUID

from src.entity.entity import Order
from src.infrastructure.db import get_db, SessionLocal
from src.models.order import OrderDraft, OrderSummary
from src.repository.order_repository import OrderRepository
from src.service.menu_service import calculate_cake_price


def update_order_draft(existing_order: OrderDraft, new_order: OrderDraft) -> OrderDraft:
    if new_order is None:
        return OrderDraft()
    existing = existing_order.model_dump(exclude_none=True)
    new = new_order.model_dump(exclude_none=True)
    print("EXISTING:", existing)
    print("NEW:", new)
    return OrderDraft.model_validate({**existing, **new})


def is_order_draft_complete(order: OrderDraft) -> bool:
    return all([
        order.pickup_date,
        order.pickup_time,
        order.servings,
        order.flavor,
        order.decoration
    ])


def save_order(customer_id: str, order_summary: OrderSummary) -> UUID:
    order = Order(customer_id=customer_id, order_details=order_summary.order.model_dump_json(),
                  price=order_summary.pricing.total_price, last_update=datetime.datetime.now())
    with SessionLocal.begin() as session:
        repository = OrderRepository(session)
        saved_order = repository.save(order)
        return saved_order.id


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
