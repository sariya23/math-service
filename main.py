from internal.core.linear_equation import LinearEquation
from internal.core.sign import Sign

l = LinearEquation()
l.generate_simple(sign=Sign.PLUS, with_float=True)
print(l)