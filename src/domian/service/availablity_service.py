import datetime
from datetime import date, time
from zoneinfo import ZoneInfo

from src.domian.availability import AvailabilityResult, Reason

taken_dates = []
TZ = ZoneInfo("Europe/Warsaw")


def check_availability(pickup_date: date, pickup_time: time) -> AvailabilityResult:
    pickup_dete_time = datetime.datetime.combine(pickup_date, pickup_time.replace(tzinfo=None),
                                                 ).astimezone(TZ)
    if not pickup_dete_time > datetime.datetime.now(TZ):
        return AvailabilityResult(is_available=False, reason=Reason.PAST_DATE)
    if not pickup_dete_time.weekday() < 6:
        return AvailabilityResult(is_available=False, reason=Reason.BAKERY_CLOSED)
    if not (time(9, 0, 0, 0, TZ)
            <= pickup_dete_time.time() <=
            time(17, 0, 0, 0, TZ)):
        return AvailabilityResult(is_available=False, reason=Reason.OUTSIDE_WORKING_HOURS)
    if pickup_dete_time in taken_dates:
        return AvailabilityResult(is_available=False, reason=Reason.SLOT_TAKEN)

    return AvailabilityResult(is_available=True)
