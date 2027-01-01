import pytest

from internal.lib.number import is_int


class TestLibNumber:
    @pytest.mark.parametrize("value,expected", [
        (-1, True),
        (1, True),
        (-1.0, True),
        (1.0, True), 
        (2.4, False), 
        (-2.4, False), 
        (0, True)])
    def test_is_int(self, value, expected):
        result = is_int(value=value)
        assert result == expected