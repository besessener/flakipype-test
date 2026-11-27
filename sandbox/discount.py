"""Discounts on a price."""


def discounted_cents(cents: int, percent: int) -> int:
    # A discount never makes the price negative.
    return max(0, cents - percent)
