
import pandas as pd
import numpy as np

def select_price(df: pd.DataFrame, price_col: str = None) -> pd.Series:
    candidates = [price_col] if price_col else [c for c in ["Adj Close","Close"] if c in df.columns]
    col = candidates[0] if candidates else df.columns[0]
    return df[col].rename("Price")

def clean_prices(price: pd.Series) -> pd.Series:
    price = price.asfreq("B")
    price = price.interpolate(method="time").ffill().bfill()
    return price

def compute_returns(price: pd.Series, method: str = "log") -> pd.Series:
    if method == "log":
        ret = np.log(price).diff().dropna()
    else:
        ret = price.pct_change().dropna()
    ret.name = "Return"
    return ret
