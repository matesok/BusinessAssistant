from enum import Enum

from pydantic import BaseModel, Field


class Reason(str, Enum):
    PAST_DATE = 'PAST_DATE',
    BAKERY_CLOSED = 'BAKERY_CLOSED'
    OUTSIDE_WORKING_HOURS = 'OUTSIDE_WORKING_HOURS',
    SLOT_TAKEN = 'SLOT_TAKEN'


class AvailabilityResult(BaseModel):
    is_available: bool = Field(description="Whether or not the availability is available")
    reason: Reason = Field(description="Why slot is not available. If it is available reason is none", default=None)
