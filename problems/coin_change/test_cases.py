import pytest

from .solution import coin_change


def test_coin_change_basic():
    assert coin_change([1, 2, 5], 11) == 3  # 5+5+1
    assert coin_change([2], 3) == -1
    assert coin_change([1], 0) == 0


def test_coin_change_large():
    assert coin_change([186, 419, 83, 408], 6249) == 20


@pytest.mark.parametrize(
    "coins,amount,expected",
    [
        ([1, 2, 5], 11, 3),
        ([2], 3, -1),
        ([1], 0, 0),
        ([1, 3, 4, 5], 7, 2),
    ],
)
def test_coin_change_parametrized(coins, amount, expected):
    assert coin_change(coins, amount) == expected
