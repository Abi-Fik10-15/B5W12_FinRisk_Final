
import argparse
import pandas as pd
from src.data_loading import load_from_csv, load_from_yfinance
from src.preprocessing import select_price, clean_prices, compute_returns
from src.eda import summary_table, plot_price, plot_returns_hist, plot_drawdown
from src.risk_metrics import sharpe_ratio, var_historical, var_parametric, expected_shortfall
from src.utils import data_path, reports_path, ensure_dir

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--symbol", required=True)
    parser.add_argument("--csv", default="data/raw/prices.csv")
    parser.add_argument("--start", default=None)
    parser.add_argument("--end", default=None)
    parser.add_argument("--rfr", type=float, default=0.0)
    args = parser.parse_args()

    if args.symbol.upper() == "LOCAL_CSV":
        df = load_from_csv(args.csv)
    else:
        df = load_from_yfinance(args.symbol, start=args.start, end=args.end)

    price = select_price(df)
    price = clean_prices(price)
    rets = compute_returns(price)

    ensure_dir(data_path("processed"))
    ensure_dir(reports_path("figures"))

    summary = summary_table(price, rets)
    summary.to_csv(data_path("processed", "summary.csv"), index=False)

    metrics = pd.DataFrame([{
        "SharpeRatio": sharpe_ratio(rets, args.rfr),
        "VaR_Hist_95": var_historical(rets),
        "VaR_Param_95": var_parametric(rets),
        "ExpectedShortfall_95": expected_shortfall(rets)
    }])
    metrics.to_csv(data_path("processed","metrics.csv"), index=False)

    plot_price(price)
    plot_returns_hist(rets)
    plot_drawdown(price)

    print("Pipeline completed. Outputs saved in data/processed and reports/figures.")

if __name__ == "__main__":
    main()
