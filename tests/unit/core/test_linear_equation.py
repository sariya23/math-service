from decimal import Decimal

import pytest

from internal.core.linear_equation import ErrorParameterUndefinied, LinearEquation
from internal.core.sign import Sign


class TestLinearEquastion:
    def test_generate_simple_equation_plus_integer(self):
        linear_equastion = LinearEquation()
        linear_equastion.generate_simple(sign=Sign.PLUS, with_float=False)
        
        assert isinstance(linear_equastion.a, int)
        assert isinstance(linear_equastion.x, int)
        assert isinstance(linear_equastion.answer, int)
        assert linear_equastion.a + linear_equastion.x == linear_equastion.answer
    
    def test_generate_simple_equation_plus_float(self):
        linear_equastion = LinearEquation()
        linear_equastion.generate_simple(sign=Sign.PLUS, with_float=True)
        
        assert isinstance(linear_equastion.a, Decimal)
        assert isinstance(linear_equastion.x, (int, Decimal))
        assert isinstance(linear_equastion.answer, Decimal)
        assert linear_equastion.a + linear_equastion.x == linear_equastion.answer
    
    def test_linear_equation_exception_undefinied_parameter_a(self):
        linear_equastion = LinearEquation()
        with pytest.raises(ErrorParameterUndefinied):
            _ = linear_equastion.a

    def test_linear_equation_exception_undefinied_parameter_x(self):
        linear_equastion = LinearEquation()
        with pytest.raises(ErrorParameterUndefinied):
            _ = linear_equastion.x

    def test_linear_equation_exception_undefinied_parameter_answer(self):
        linear_equastion = LinearEquation()
        with pytest.raises(ErrorParameterUndefinied):
            _ = linear_equastion.answer