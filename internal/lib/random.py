from decimal import Decimal
from random import choice, randint


def random_int_exclude_zero(start: int = 1, end: int = 1000) -> int:
    random_int = randint(start, end)
    return random_int * choice((-1, 1))


def random_float_exclude_zero(start: int = 1, end: int = 1000) -> Decimal:
    random_float = Decimal(randint(start, end) * 100 + randint(1, 99)) / 100
    random_float *= choice((-1, 1))
    return random_float