import pytest

def is_even(no):
    return no % 2 == 0


@pytest.mark.parametrize(
    "no, expected",[(2, True),(4, True),(6, True),(7, False),(-2, True),(-3, False)])

def test_is_even(no, expected):
    assert is_even(no) == expected

import pytest

@pytest.mark.smoke
def test_login():
    assert True

@pytest.mark.smoke
def test_homepage():
    assert 10 == 10

@pytest.mark.smoke
def test_logout():
    assert "logout" == "logout"


def test_addition():
    assert 5 + 5 == 10