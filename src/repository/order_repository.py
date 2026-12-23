from typing import List

from sqlalchemy import select
from sqlalchemy.orm import Session

from src.entity.entity import Order, OrderStatus


class OrderRepository:

    def __init__(self, session: Session):
        self.session = session

    def save(self, order: Order) -> Order:
        self.session.add(order)
        self.session.flush()
        return order

    def get_by_id(self, order_id: int) -> Order:
        select_stat= select(Order).where(Order.id == order_id)

        return self.session.execute(select_stat).first()

    def find_all(self) -> List[Order]:
        return self.session.execute(select(Order)).all()

    def find_by_customer_id(self, customer_id: int) -> List[Order]:
        select_stat= select(Order).where(Order.customer_id == customer_id)
        return self.session.execute(select_stat).all()

    def find_by_status(self, status: OrderStatus) -> List[Order]:
        select_stat= select(Order).where(Order.status == status.__str__())
        return self.session.execute(select_stat).all()
