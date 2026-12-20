from pydantic import BaseModel, Field


class MenuItem(BaseModel):
    flavor: str = Field(description="Cake flavor")
    price_per_portion: float = Field(description="Price per one portion of a cake", gt=0)
