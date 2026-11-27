"""Shipping costs of an order."""

FREE_FROM_CENTS = 5000
SHIPPING_CENTS = 490


def shipping_cents(order_cents: int) -> int:
    # Orders from 50 euros on ship for free.
    return 0 if order_cents > FREE_FROM_CENTS else SHIPPING_CENTS
