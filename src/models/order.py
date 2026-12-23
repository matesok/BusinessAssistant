import enum
from datetime import date, datetime, time
from enum import StrEnum

from pydantic import BaseModel, Field

from src.models.availability import AvailabilityResult
from src.models.price_calculation_result import PriceCalculationResult


class OrderDraft(BaseModel):
    pickup_date: date | None = Field(description="Order pickup date", default=None)
    pickup_time: time | None = Field(description="Order pickup time", default=None)
    servings: int | None = Field(description="Number of servings of cake", gt=0, default=None)
    flavor: str | None = Field(description="Cake flavor", default=None)
    occasion: str | None = Field(
        default=None,
        description=(
            "The event or celebration for which the cake is ordered. "
            "Examples: urodziny, wesele, komunia, rocznica."
        )
    )
    decoration: str | None = Field(
        default=None,
        description=(
            "Requested visual decoration, design, colors, "
            "inscriptions or decorative elements of the cake. "
            "Examples: kwiaty, figurki, napis urodzinowy."
        )
    )
    additional_info: str | None = Field(description="Additional information about an order", default=None)


class OrderSummary(BaseModel):
    order: OrderDraft
    pricing: PriceCalculationResult


class OrderState(StrEnum):
    DRAFT = enum.auto()
    PENDING_APPROVAL = enum.auto()
    CANCELLED = enum.auto()
    AWAITING_CONFIRMATION = enum.auto()
    SUBMITTED = enum.auto()
