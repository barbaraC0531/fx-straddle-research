# Long-leg protection in severe short-leg months

This descriptive diagnostic uses the frozen Method E positions over 2013–2025. It was designed after the 2021–2025 holdout outcomes were observed. Within each period, months are ranked by short-sleeve net P&L alone. The primary cohort contains the worst 10% of short months, rounded up. The full-history cohort ranks all 156 months together, so it differs from combining the two period-specific cohorts.

The aggregate signed offset divides total long-sleeve net P&L in the selected months by the absolute total short-sleeve net loss in those months. A positive ratio records cushioning across the cohort. A negative ratio records additional loss from the long sleeve.

| Period | Worst 10% months | Long profitable | Both sleeves lost | Long fully offset short loss | Short net | Long net | Combined net | Aggregate offset |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2013–2020 development | 10 | 6 | 4 | 2 | −$54,667 | +$2,161 | −$52,506 | 4.0% |
| 2021–2025 later period | 6 | 6 | 0 | 1 | −$31,695 | +$16,336 | −$15,360 | 51.5% |
| 2013–2025 full history | 16 | 12 | 4 | 1 | −$87,189 | +$16,709 | −$70,480 | 19.2% |

The long sleeve cushioned some severe short-leg losses, with substantial variation across periods. In the full-history worst 5% short months, the aggregate offset was 9.0% across eight months. The development-period worst 5% offset was −11.0% across five months. Across all 61 full-history months with a short loss, the offset was 47.3%. These cohorts overlap and are descriptive. The selected later-period cohort has six observations, so the 51.5% aggregate offset does not describe a typical month or establish future tail protection.

The separate [worst combined-portfolio month audit](final-cross-period-audit.md) selects months by total portfolio P&L and identifies the dominant source of portfolio drawdowns. This diagnostic selects months by the short sleeve, which includes episodes where the long sleeve helps. Both views show that severe short-volatility exposure remains material. Monthly settlement P&L does not measure intramonth margin or liquidity protection.

The [aggregate cohort data](../data/phase5/conditional-long-leg-protection-summary.csv) come from the workspace's `long_leg_downside_protection_20261203` analysis. Its 156 monthly totals and 624 trades reconcile to the original development and holdout outputs. The published file contains aggregate derived results.
