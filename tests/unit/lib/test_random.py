from decimal import Decimal

from internal.lib.random import random_float_exclude_zero, random_int_exclude_zero


class TestRandom:
    def test_random_int_exclude_zero_default(self):
        result = random_int_exclude_zero()
        assert isinstance(result, int)
        assert result != 0
        assert 1 <= abs(result) <= 1000
    
    def test_random_int_exclude_zero(self):
        result = random_int_exclude_zero(start=1, end=10)
        assert isinstance(result, int)
        assert result != 0
        assert 1 <= abs(result) <= 10

    def test_random_float_exclude_zero_default(self):
        result = random_float_exclude_zero()
        assert isinstance(result, Decimal)
        assert result != 0
        assert 1 <= abs(result) <= 1000
    
    def test_random_float_exclude_zero(self):
        result = random_float_exclude_zero(start=1, end=10)
        assert isinstance(result, Decimal)
        assert result != 0
        assert 1 <= abs(result) <= 10