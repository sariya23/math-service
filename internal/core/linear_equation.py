from internal.core.sign import Sign
from internal.lib.random import random_int_exclude_zero

class LinearEquation: 
    def __init__(self) -> None:
        self.__a = None
        self.__x = None
        self.__answer = None
    
    @property
    def a(self) -> None | float:
        return self.__a
    
    @property
    def x(self) -> None | float:
        return self.__x
    
    @property
    def answer(self) -> None | float:
        return self.__answer
       
    def generate_simple(self, sign: Sign):
        a, answer = random_int_exclude_zero(), random_int_exclude_zero()
        self.__a = a
        self.__answer = answer
        match sign:
            # a + x = answer
            case Sign.PLUS:
                self.__x = self.__answer - self.__a
    
    def __repr__(self) -> str:
        return f"{self.__a} {'+ ' + str(self.__x) if self.__x > 0 else '- ' + str(abs(self.__x))} = {self.__answer}"
        