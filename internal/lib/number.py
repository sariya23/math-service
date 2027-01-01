from decimal import Decimal


def is_int(*, value: int | Decimal) -> bool:
    return value % 1 == 0