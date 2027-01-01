from decimal import Decimal

from internal.core.sign import Sign
from internal.lib.number import is_int
from internal.lib.random import random_float_exclude_zero, random_int_exclude_zero


class ErrorParameterUndefinied(Exception):
    pass

class LinearEquation: 
    def __init__(self) -> None:
        self.__a: int | Decimal | None = None
        self.__x: int | Decimal | None = None
        self.__answer: int | Decimal | None = None
    
    @property
    def a(self) -> Decimal | int:
        if self.__a is None:
            raise ErrorParameterUndefinied()
        if is_int(value=self.__a):
            return int(self.__a)
        return self.__a
    
    @property
    def x(self) -> Decimal | int:
        if self.__x is None:
            raise ErrorParameterUndefinied()
        if is_int(value=self.__x):
            return int(self.__x)
        return self.__x
    
    @property
    def answer(self) -> Decimal | int:
        if self.__answer is None:
            raise ErrorParameterUndefinied()
        if is_int(value=self.__answer):
            return int(self.__answer)
        return self.__answer
       
    def generate_simple(self, *, sign: Sign, with_float: bool):
        a: int | Decimal
        answer: int | Decimal
        if not with_float:
            a, answer = random_int_exclude_zero(), random_int_exclude_zero()
        else:
            a, answer = random_float_exclude_zero(), random_float_exclude_zero()
        self.__a = a
        self.__answer = answer
        match sign:
            # a + x = answer
            case Sign.PLUS:
                self.__x = self.__answer - self.__a
    
    def __repr__(self) -> str:
        if self.__x is None:
            return "LinearEquation()"
        return f"{self.__a} {'+ ' + str(self.__x) if self.__x > 0 else '- ' + str(abs(self.__x))} = {self.__answer}"
        