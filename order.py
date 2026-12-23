import time
import datetime
from decimal import Decimal

from src.infrastructure.db import Base, engine
from src.models.order import OrderSummary, OrderDraft
from src.models.price_calculation_result import PriceCalculationResult
from src.service.order_service import save_order



if __name__ == "__main__":
    Base.metadata.create_all(bind=engine)
    save_order("1193", OrderSummary(
        order=OrderDraft(pickup_date=datetime.datetime.today().date(), pickup_time=datetime.time(15, 30, 45),
                         servings=30, flavor='malinowy', decoration="test"),
        pricing=PriceCalculationResult(flavor="xd", total_price=Decimal(333), servings=3, price_per_portion=Decimal(12))
    ))