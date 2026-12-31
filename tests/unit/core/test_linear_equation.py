from internal.core.linear_equation import LinearEquation
from internal.core.sign import Sign

class TestLinearEquastion:
    def test_generate_simple_equation_plus(self):
        linear_equastion = LinearEquation()
        generated = linear_equastion.generate_simple(sign=Sign.PLUS)
        
        assert generated.a + generated.x == generated.result