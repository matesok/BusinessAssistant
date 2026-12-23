import datetime
import enum
import uuid
from decimal import Decimal
from enum import StrEnum
from numbers import Number

from sqlalchemy import JSON, Enum
from sqlalchemy.orm import Mapped
from sqlalchemy.testing.schema import mapped_column

from src.models.order import OrderState
from src.infrastructure.db import Base


class OrderStatus(StrEnum):
    PENDING_APPROVAL = enum.auto()
    CONFIRMED = enum.auto()
    REJECTED = enum.auto()
    CANCELLED = enum.auto()
    DONE = enum.auto()


class Order(Base):
    __tablename__ = "order"

    id: Mapped[uuid.UUID] = mapped_column(primary_key=True, default=uuid.uuid4)
    creation_date: Mapped[datetime.datetime] = mapped_column(default=datetime.datetime.now(tz=datetime.timezone.utc))
    customer_id: Mapped[str] = mapped_column()
    order_details: Mapped[dict] = mapped_column(JSON, nullable=False)
    price: Mapped[Decimal] = mapped_column(nullable=False)
    status: Mapped[OrderStatus] = mapped_column(
        Enum(OrderStatus, name="order_state"),
        nullable=False,
        default=OrderState.PENDING_APPROVAL
    )
    last_update: Mapped[datetime.datetime] = mapped_column()
