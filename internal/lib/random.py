from random import randint, random

def random_int_exclude_zero(start: int = 1, end: int = 1000) -> int:
    is_negative = random() < 0.5
    random_int = randint(start, end)
    if is_negative:
        return random_int * -1
    return random_int