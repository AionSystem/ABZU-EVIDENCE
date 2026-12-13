"""Environment check: `deal` runtime contracts are live (not disabled) in the test environment."""
import deal
import pytest


@deal.pre(lambda x: x > 0)
def positive_func(x):
    return x * 2


@deal.inv(lambda self: self.x >= 0)
class Counter:
    def __init__(self):
        self.x = 0

    def increment(self):
        self.x += 1


def test_pre_contract_fires_on_bad_input():
    with pytest.raises(deal.ContractError):
        positive_func(-5)


def test_pre_contract_allows_good_input():
    assert positive_func(2) == 4


def test_post_contract_fires_on_bad_output():
    @deal.post(lambda result: result > 10)
    def small():
        return 5

    with pytest.raises(deal.ContractError):
        small()


def test_inv_contract_fires_on_invariant_violation():
    c = Counter()
    c.increment()
    with pytest.raises(deal.ContractError):
        c.x = -5


def test_contracts_not_disabled_globally():
    with pytest.raises(deal.ContractError):
        positive_func(-1)
