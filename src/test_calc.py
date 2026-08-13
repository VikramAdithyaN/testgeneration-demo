import pytest
from src.calc import add, divide, is_even

def test_add():
    assert add(2, 3) == 5
    assert add(-1, 1) == 0
    assert add(0, 0) == 0
    assert add(0, 5) == 5
    assert add(10**6, 10**6) == 2000000

def test_divide():
    assert divide(6, 2) == 3
    assert divide(-4, 2) == -2
    assert divide(5, 1) == 5
    assert divide(1, 0.0001) == 10000.0

def test_divide_by_zero():
    with pytest.raises(ValueError, match="division by zero"):
        divide(1, 0)

def test_is_even():
    assert is_even(2) is True
    assert is_even(3) is False
    assert is_even(0) is True
    assert is_even(-2) is True
    assert is_even(-3) is False
    assert is_even(10**18) is True
    assert is_even(-10**18) is True

# Mocking external dependencies is not necessary for the current implementation,
# but if future implementations involve I/O, network calls, or randomness,
# appropriate mocking should be added to isolate functionality.