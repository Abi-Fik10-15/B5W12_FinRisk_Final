
import numpy as np
from scipy.stats import norm

def sharpe_ratio(returns, risk_free_rate=0.0, periods_per_year=252):
    excess = returns - (risk_free_rate / periods_per_year)
    mu = excess.mean() * periods_per_year
    sigma = excess.std(ddof=1) * np.sqrt(periods_per_year)
    return np.nan if sigma == 0 else mu / sigma

def var_historical(returns, confidence=0.95):
    q = 1 - confidence
    return -np.quantile(returns, q)

def var_parametric(returns, confidence=0.95):
    mu = returns.mean()
    sigma = returns.std(ddof=1)
    z = norm.ppf(1 - confidence)
    return -(mu + z*sigma)

def expected_shortfall(returns, confidence=0.95):
    q = 1 - confidence
    var_thresh = np.quantile(returns, q)
    return -returns[returns <= var_thresh].mean()
