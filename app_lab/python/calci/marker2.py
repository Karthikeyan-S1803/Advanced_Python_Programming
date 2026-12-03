import pytest

@pytest.mark.smoke
def test_login():
    assert True

@pytest.mark.skip(reason="Skipping homepage test")
def test_homepage():
    assert 10 == 10

@pytest.mark.slow
def test_logout():
    assert "logout" == "logout"


def test_addition():
    assert 5 + 5 == 10