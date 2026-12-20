from decimal import Decimal

from src.domian.menu_item import MenuItem
from src.domian.price_calculation_result import PriceCalculationResult

rasberry = MenuItem(flavor="malinowy", price_per_portion=18.0)
chocolate = MenuItem(flavor="czekoladowy", price_per_portion=20.0)
vanilla = MenuItem(flavor="waniliowy", price_per_portion=16.0)
pistachio = MenuItem(flavor="pistacjowy", price_per_portion=24.0)


def get_bakery_menu() -> list[MenuItem]:
    return [rasberry, chocolate, vanilla, pistachio]


def calculate_cake_price(flavor: str, servings: int) -> PriceCalculationResult:
    if servings <= 0:
        raise ValueError("Servings must be greater than zero")

    normalized_flavor = flavor.strip().casefold()

    available_items = get_bakery_menu()
    desired_item = next(filter(lambda item: item.flavor.casefold() == normalized_flavor, available_items), None)
    if desired_item is None:
        raise ValueError(f"Flavor '{flavor}' is not available")

    total_price = desired_item.price_per_portion * servings
    return PriceCalculationResult(flavor=normalized_flavor,
                                  servings=servings, total_price=total_price,
                                  price_per_portion=desired_item.price_per_portion,
                                  currency="PLN")