
import pandas as pd
from pathlib import Path
import yfinance as yf

def load_from_csv(path: str | Path, date_col: str = "Date") -> pd.DataFrame:
    df = pd.read_csv(path)
    df[date_col] = pd.to_datetime(df[date_col])
    df = df.set_index(date_col).sort_index()
    return df

def load_from_yfinance(symbol: str, start: str = None, end: str = None) -> pd.DataFrame:
    df = yf.download(symbol, start=start, end=end, progress=False)
    df.index = pd.to_datetime(df.index)
    return df
