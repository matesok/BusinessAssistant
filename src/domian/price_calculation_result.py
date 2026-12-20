from decimal import Decimal
from typing import Literal

from pydantic import BaseModel, Field, ConfigDict


class PriceCalculationResult(BaseModel):
    model_config = ConfigDict(frozen=True)

    servings: int = Field(
        gt=0,
        description="Number of cake servings"
    )

    flavor: str = Field(
        min_length=1,
        description="Selected cake flavor"
    )

    total_price: Decimal = Field(
        gt=0,
        decimal_places=2,
        description="Total calculated price of the cake"
    )

    price_per_portion: Decimal = Field(
        gt=0,
        decimal_places=2,
        description="Price per single cake serving"
    )

    currency: Literal["PLN"] = Field(
        default="PLN",
        description="Currency of the calculated price"
    )