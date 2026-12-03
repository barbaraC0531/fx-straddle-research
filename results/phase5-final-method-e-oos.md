# Final Method E retrospective holdout evaluation

## Scope and status

Method E was frozen before this run: each month, rank current one-month ATM implied volatility relative to that currency's expanding historical mean; buy the two lowest deviations and sell the two highest. Position sizing remained USD 250 absolute vega per position. No warning gate, re-ranking rule or holdout-selected risk adjustment was added.

The evaluation covers every expiry month from January 2021 through December 2025. These years had previously been examined for the raw-IV benchmark, so the result is a retrospective later-period holdout rather than a pristine untouched out-of-sample test.

## Headline result

| Metric | Result |
| --- | ---: |
| Evaluable months | 60 / 60 |
| Eligible currency-month candidates | 720 / 720 |
| Settled positions | 240 / 240 |
| Gross P&L | +$67,806 |
| Modeled option execution cost | −$20,695 |
| Net P&L | **+$47,111** |
| Mean monthly net P&L | +$785 |
| Annualized Sharpe | **0.848** |
| Maximum drawdown | $17,189 |
| Positive months | 33 / 60 |
| Positive complete years | 4 / 5 |

Annual net P&L was +$17,166 in 2021, −$5,260 in 2022, +$6,426 in 2023, +$18,008 in 2024 and +$10,771 in 2025.

## Economic robustness

The long leg contributed +$23,998 and the short leg +$23,113. Net P&L remained positive as modeled execution cost increased:

| Cost multiplier | Net P&L |
| ---: | ---: |
| 0.5× | +$57,459 |
| 1.0× | +$47,111 |
| 1.5× | +$36,764 |
| 2.0× | +$26,417 |

The cross-sectional mechanism also retained the development-sample direction. Moving one rank toward higher IV deviation was associated with $74.29 more premium, only $22.47 more terminal payoff and $53.82 lower net long-straddle P&L. Equivalently, buying low-deviation and selling high-deviation currencies retained a favorable ordering in this later period.

## Uncertainty and dependence

HAC(4) inference and 20,000 noncircular six-month block-bootstrap replications produced:

- Mean monthly net P&L: +$785, with a 95% interval of −$203 to +$1,774 (two-sided p = 0.12).
- 95% interval for total P&L: **−$15,948 to +$99,621**.
- 95% interval for annualized Sharpe: −0.308 to 1.864.

The intervals include zero, so the 60-month evidence leaves the expected monthly net P&L uncertain at the conventional 5% level. The p-value describes the frequency of a sample mean at least this extreme under a zero-mean assumption; it is not the probability that the strategy has a zero expected return. Profits were also concentrated: MXN contributed +$22,265 and CHF +$15,007, together about 79% of total net P&L. NOK was the largest negative currency contributor at −$2,078.

## Interpretation

The frozen Method E rule passed the economic replication check: it remained profitable over the full later-period sample, both legs contributed, four of five years were positive and the result survived doubled modeled cost. The evidence is not strong enough to claim statistical confirmation, broad currency independence, an all-weather strategy or a deployable warning system.

The accompanying files are in [`data/phase5`](../data/phase5): monthly and annual P&L, leg and currency decomposition, cost sensitivity, mechanism slopes, the primary result and the uncertainty report.

The [same-period raw-IV comparison](phase5-raw-iv-comparison.md) and [conditional long-leg risk analysis](phase5-long-leg-risk.md) provide additional interpretation for the presentation. Their analyses were completed after the Method E holdout result was observed.
