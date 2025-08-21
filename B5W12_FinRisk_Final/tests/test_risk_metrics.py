
import numpy as np
import pandas as pd
from src.risk_metrics import sharpe_ratio, var_historical, var_parametric, expected_shortfall

def test_metrics_signs():
    rng = np.random.default_rng(42)
    rets = pd.Series(rng.normal(0, 0.01, 1000))
    assert sharpe_ratio(rets) != 0
    assert var_historical(rets) > 0
    assert var_parametric(rets) > 0
    assert expected_shortfall(rets) > 0
