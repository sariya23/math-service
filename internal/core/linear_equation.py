from internal.core.sign import Sign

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
        self.__a = 20
        self.__x = 20 
        self.__answer = 40