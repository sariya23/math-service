from random import randint, choice
from decimal import Decimal

def random_int_exclude_zero(start: int = 1, end: int = 1000) -> int:
    random_int = randint(start, end)
    return random_int * choice((-1, 1))


def random_float_exclude_zero(start: int = 1, end: int = 1000) -> Decimal:
    random_float = Decimal(randint(-100000, 100000)) / 100
    return random_float * choice((-1, 1))