import pytest
from cal import add, divide, sub


# Addition test cases
def test_add_positive():
    assert add(2, 3) == 5

def test_add_negative():
    assert add(-2, -3) == -5

def test_add_zero():
    assert add(5, 0) == 5


# Subtraction test cases
def test_sub_positive():
    assert sub(10, 5) == 5

def test_sub_negative():
    assert sub(-5, -3) == -2


# Division test cases
def test_divide_positive():
    assert divide(10, 2) == 5

def test_divide_decimal():
    assert divide(5, 2) == 2.5

def test_divide_by_zero():
    with pytest.raises(ZeroDivisionError):
        divide(10, 0)


# Type error test
def test_add_type_error():
    with pytest.raises(TypeError):
        add(2, "3")