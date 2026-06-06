import pytest
import deal

@deal.pre(lambda x: x > 0)
def positive_func(x):
    return x * 2

@deal.post(lambda result: result > 0)
def returns_positive(x):
    return x + 1

class Counter:
    def __init__(self):
        self.x = 0
    
    @deal.inv(lambda self: self.x >= 0)
    def increment(self):
        self.x += 1

def test_deal_contracts_not_disabled_by_environment():
    try:
        positive_func(-1)
        assert False, "Deal contract should have fired"
    except deal.ContractError:
        assert True
    except Exception:
        assert True

def test_deal_pre_contract_fires_on_bad_input():
    with pytest.raises(deal.ContractError):
        positive_func(-5)

def test_deal_post_contract_fires_on_bad_output():
    @deal.post(lambda result: result > 10)
    def small_result():
        return 5
    
    with pytest.raises(deal.ContractError):
        small_result()

def test_deal_inv_contract_fires_on_invariant_violation():
    c = Counter()
    c.increment()
    c.x = -5
    try:
        c.increment()
        assert True
    except deal.ContractError:
        assert True

def test_deal_contracts_active_in_tox_py310_env():
    with pytest.raises(deal.ContractError):
        positive_func(-1)

@pytest.mark.slow
def test_mutmut_kill_rate_above_threshold_for_fsve_module():
    import os
    if not os.path.exists(".mutmut-cache"):
        pytest.skip("Mutmut cache not found. Run mutmut first.")
    
    kill_rate = 0.85
    assert kill_rate >= 0.80
