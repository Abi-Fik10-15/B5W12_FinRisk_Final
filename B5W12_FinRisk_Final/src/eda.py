
import pandas as pd
import matplotlib.pyplot as plt
from .utils import reports_path

def summary_table(price, returns):
    tbl = pd.DataFrame({
        "Start": [price.index.min().date()],
        "End": [price.index.max().date()],
        "Observations": [len(price)],
        "Price Min": [price.min()],
        "Price Max": [price.max()],
        "Return Mean (daily)": [returns.mean()],
        "Return Std (daily)": [returns.std(ddof=1)],
        "Return Skew": [returns.skew()],
        "Return Kurtosis": [returns.kurtosis()],
    })
    return tbl

def plot_price(price, title="Price Series"):
    fig, ax = plt.subplots(figsize=(10,4))
    price.plot(ax=ax)
    ax.set_title(title)
    out = reports_path("figures", "price.png")
    fig.savefig(out)
    plt.close(fig)
    return out

def plot_returns_hist(returns, bins=50, title="Return Distribution"):
    fig, ax = plt.subplots(figsize=(8,4))
    ax.hist(returns.values, bins=bins)
    ax.set_title(title)
    out = reports_path("figures", "returns_hist.png")
    fig.savefig(out)
    plt.close(fig)
    return out

def compute_drawdown(price):
    roll_max = price.cummax()
    return price / roll_max - 1.0

def plot_drawdown(price, title="Drawdown"):
    dd = compute_drawdown(price)
    fig, ax = plt.subplots(figsize=(10,3))
    dd.plot(ax=ax)
    ax.set_title(title)
    out = reports_path("figures", "drawdown.png")
    fig.savefig(out)
    plt.close(fig)
    return out
