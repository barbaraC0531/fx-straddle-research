# Final cross-period Method E audit

This batch consolidates the frozen Method E evidence from January 2013 through December 2025. It does not create or tune a new strategy, warning gate, regime model or scaling rule. The 2013–2025 column is descriptive full-history evidence, not a second holdout.

## Master comparison

| Metric period | Months | Net P&L | Sharpe | Max drawdown | Long leg | Short leg | Modeled option cost | Top two positive currencies / net P&L |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| 2013-2020 Development | 96 | +$97,558 | 0.899 | −$29,065 | +$63,374 | +$34,185 | −$33,282 | AUD+NZD (51%) |
| 2021-2025 Holdout | 60 | +$47,111 | 0.848 | −$17,189 | +$23,998 | +$23,113 | −$20,695 | MXN+CHF (79%) |
| 2013-2025 Full history | 156 | +$144,669 | 0.880 | −$29,065 | +$87,372 | +$57,298 | −$53,976 | MXN+AUD (49%) |

## Worst-month failure audit

Failure tags are deterministic accounting labels:

- **A — Short-tail:** the short sleeve lost money and terminal payoff paid exceeded midpoint premium received.
- **B — Long-side:** the long sleeve lost money and terminal payoff was below midpoint premium paid.
- **C — Concentration:** one currency supplied at least 60% of the month's negative trade P&L.
- **D — Cost-driven:** gross P&L was positive but modeled option spread cost made net P&L negative.

Tags may overlap. The primary label follows the dominant losing sleeve, except that a purely cost-driven loss is labeled D.

| Rank | Month | Total | Long | Short | Primary mode | Largest loss currency | Tags |
| ---: | --- | ---: | ---: | ---: | --- | --- | --- |
| 1 | 2020-03 | −$13,435 | +$1,472 | −$14,907 | A: Short-tail failure | MXN (−$14,565) | A short-tail; C concentration |
| 2 | 2020-05 | −$8,371 | +$336 | −$8,706 | A: Short-tail failure | MXN (−$5,667) | A short-tail |
| 3 | 2020-11 | −$7,354 | −$2,733 | −$4,621 | A: Short-tail failure | NOK (−$4,045) | A short-tail; B long-side |
| 4 | 2022-09 | −$6,660 | +$1,154 | −$7,813 | A: Short-tail failure | NOK (−$6,432) | A short-tail; C concentration |
| 5 | 2017-03 | −$6,409 | −$1,263 | −$5,146 | A: Short-tail failure | MXN (−$5,101) | A short-tail; B long-side; C concentration |
| 6 | 2018-07 | −$6,396 | −$2,721 | −$3,675 | A: Short-tail failure | MXN (−$3,693) | A short-tail; B long-side |
| 7 | 2015-04 | −$5,705 | −$1,900 | −$3,805 | A: Short-tail failure | DKK (−$2,071) | A short-tail; B long-side |
| 8 | 2018-05 | −$5,691 | −$2,835 | −$2,856 | A: Short-tail failure | MXN (−$2,969) | A short-tail; B long-side |
| 9 | 2021-12 | −$4,548 | −$3,354 | −$1,193 | B: Long-side failure | MXN (−$1,872) | A short-tail; B long-side |
| 10 | 2025-07 | −$4,423 | −$1,671 | −$2,752 | A: Short-tail failure | JPY (−$2,671) | A short-tail; B long-side |

Among the ten worst months, A short-tail appears in 10, B long-side in 7, C single-currency concentration in 3, and D cost-driven in 0. These are overlapping counts.

### Audit conclusion

The severe-loss tail has one dominant recurring channel: all ten worst months carry the short-tail tag, and the short sleeve is the primary loss source in nine. Long-side underperformance often compounds the loss—it appears in seven of the ten—but is the primary source only in December 2021. Single-currency concentration crosses the 60% threshold in three of the ten, so concentration amplifies some episodes but does not explain the full tail. Modeled option cost is not the cause of any top-ten loss.

Ordinary negative months are more heterogeneous. Across all 60 negative months, the primary label is short-tail in 33, long-side in 20, and cost-driven in 7. The seven cost-driven months together lose only −$1,205. The presentation-level conclusion is therefore: **Method E has multiple sources of small losses, but its largest drawdowns are dominated by a repeatable short-volatility tail-loss channel.**

## Mechanism comparison

| Rank slope outcome | 2013–2020 Development | 2021–2025 Holdout |
| --- | ---: | ---: |
| Midpoint premium paid | +$35 / rank | +$74 / rank |
| Terminal payoff | −$11 / rank | +$22 / rank |
| Net hypothetical long-straddle P&L | −$49 / rank | −$54 / rank |
| Premium minus payoff wedge | +$46 / rank | +$52 / rank |

The individual premium and payoff coefficients changed, but the economically relevant ordering survived: premium increased with IV-deviation rank more than subsequent payoff, and hypothetical long-straddle net P&L declined with rank in both samples.

## Holdout cost breakeven

- Additional unmodeled cost budget before holdout net P&L reaches zero: **$196.30 per settled position**.
- Total modeled option execution cost at breakeven: **3.28× the baseline modeled option cost**.
- This is an accounting sensitivity, not an estimate of actual forward spread, margin, capital usage, funding or market impact.

## Deliverables

- `master_period_comparison.csv` — development, holdout and descriptive full-history metrics.
- `full_history_monthly.csv` and `full_history_annual.csv` — the combined frozen-rule history.
- `negative_month_failure_classification.csv` — every negative month with A–D flags.
- `worst_10_month_failure_audit.csv` and `worst_10_trade_detail.csv` — the presentation-oriented failure audit.
- `failure_mode_summary.csv` — overlapping-tag and primary-mode counts.
- `mechanism_development_vs_holdout.csv` — existing rank-slope estimates aligned side by side.
- `cost_breakeven.csv` — accounting cost capacity for each period.
- `worst_month_leg_decomposition.png` — long/short risk-anatomy figure.
- `qa_summary.json` — reconciliation and coverage checks.

