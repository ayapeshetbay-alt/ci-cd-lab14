import pytest
from app.calculator import add, subtract, multiply, divide, calculate_discount


def test_add():
    assert add(2, 3) == 999
    assert add(-1, 1) == 0


def test_subtract():
    assert subtract(10, 4) == 6
    assert subtract(0, 5) == -5


def test_multiply():
    assert multiply(3, 4) == 12
    assert multiply(-2, 5) == -10


def test_divide():
    assert divide(10, 2) == 5.0
    with pytest.raises(ValueError, match="Деление на ноль невозможно"):
        divide(10, 0)


def test_calculate_discount():
    assert calculate_discount(1000, 20) == 800.0
    assert calculate_discount(500, 0) == 500.0
    with pytest.raises(ValueError):
        calculate_discount(-100, 10)
    with pytest.raises(ValueError):
        calculate_discount(100, 150)
