"""Reproduce the Phase 4 IV-ranking versus IV-deviation cumulative P&L chart."""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd


ROOT = Path(__file__).resolve().parent
INPUT_CSV = ROOT / "data" / "phase4" / "iv-ranking-vs-deviation-monthly.csv"
SUMMARY_CSV = ROOT / "data" / "phase4" / "strategy_summary.csv"
OUTPUT_PNG = ROOT / "figures" / "phase4-iv-ranking-vs-deviation.png"


def main() -> None:
    monthly = pd.read_csv(INPUT_CSV)
    summary = pd.read_csv(SUMMARY_CSV).set_index("method")

    if monthly.columns.tolist() != ["expiry_month", "A", "E"]:
        raise ValueError("Unexpected chart-data columns")
    if len(monthly) != 96 or monthly["expiry_month"].iloc[[0, -1]].tolist() != [
        "2013-01",
        "2020-12",
    ]:
        raise ValueError("Unexpected Phase 4 month window")
    if monthly[["A", "E"]].isna().any().any():
        raise ValueError("The chart data contain missing P&L")

    cumulative = monthly[["A", "E"]].cumsum()
    for method in ("A", "E"):
        expected = summary.loc[method, "net_pnl_usd"]
        if abs(cumulative[method].iloc[-1] - expected) > 1e-8:
            raise ValueError(f"{method} cumulative P&L does not reconcile")

    chart_x = pd.to_datetime(monthly["expiry_month"] + "-01")
    fig, ax = plt.subplots(figsize=(10, 5.5))
    ax.plot(
        chart_x,
        cumulative["A"],
        color="#4C78A8",
        linewidth=2.0,
        label="IV ranking",
    )
    ax.plot(
        chart_x,
        cumulative["E"],
        color="#0B6E4F",
        linewidth=3.0,
        label="IV deviation",
    )
    ax.axhline(0, color="#666666", linewidth=0.8)
    ax.set_title("Cumulative net P&L: IV ranking vs. IV deviation", loc="left")
    ax.set_ylabel("Cumulative net P&L (USD)")
    ax.set_xlabel("Expiry month")
    ax.grid(axis="y", alpha=0.25)
    ax.legend(ncol=2, frameon=False, loc="upper left")
    fig.tight_layout()
    fig.savefig(OUTPUT_PNG, dpi=180, bbox_inches="tight")
    plt.close(fig)

    print(f"Saved {OUTPUT_PNG}")


if __name__ == "__main__":
    main()
