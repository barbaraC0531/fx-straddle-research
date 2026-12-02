# Phase 4: Method E entry-state diagnostic

## Question and status

Can entry-time common FX volatility conditions identify when Method E's high-deviation short leg will lose? This diagnostic is exploratory and post-result: Method E and its 2020 loss were already observed. It keeps every E trade unchanged, uses January 2013–December 2020 only and does not inspect 2021–2025. No gate, threshold, reversal or position resizing is evaluated.

The four variables were fixed before the diagnostic was run:

1. cross-sectional median within-currency IV deviation;
2. fraction of the 12 currencies with positive IV deviation;
3. cross-sectional median one-month change in 1M ATM IV;
4. cross-sectional median 63-day RV deviation from its past-only currency mean.

All inputs were observable at entry. Every regression uses a monthly intercept and HAC standard errors with four lags. The archived checks cover 96 months, 1,152 currency-month state observations and 384 unchanged Method E positions, and reconcile exactly to E's $97,558 full-sample and −$24,159 2020 net P&L.

## Main result: high volatility is not the loss state

None of the four variables significantly predicted worse short-leg net P&L or a higher subsequent terminal-payoff-to-mid-premium ratio. For short-leg net P&L, the full-sample HAC p-values ranged from 0.119 to 0.593. Point estimates generally had the opposite sign: higher broad IV states coincided with more profitable short positions.

The descriptive quintiles reinforce that result:

| State sort | Lowest quintile short P&L | Highest quintile short P&L |
| --- | ---: | ---: |
| Median IV deviation | −$319 | +$21,639 |
| Positive-deviation breadth | +$5,516 | +$23,785 |
| Median one-month IV change | +$1,044 | +$12,114 |
| Median RV deviation | −$9,015 | +$5,079 |

The quintile boundaries use the whole development sample and are descriptive, not executable entry thresholds.

![Method E short-leg outcome versus entry-time common FX states](../figures/phase4-e-entry-state-vs-short-pnl.png)

[HAC tests](../data/phase4/e_entry_state_hac_tests.csv) · [State quintiles](../data/phase4/e_entry_state_quintile_summary.csv)

## Why 2020 is not one simple regime

Method E's short-leg payoff-to-mid-premium ratio rose from 0.806 in 2013–2019 to 1.224 in 2020, while short-leg net P&L fell from +$54,754 to −$20,569. The monthly sequence shows at least two distinct failure mechanisms:

- **March 2020:** median IV change was at the 96.9th percentile, but lagged RV deviation was at only the 12.5th percentile. The short payoff/premium ratio reached 4.924 and the leg lost $14,907. Option prices had begun repricing, but the subsequent tail move still outran entry premium.
- **April 2020:** median IV deviation and median IV change were both at the 100th percentile. The short payoff/premium ratio was only 0.254 and the leg earned $9,325. By this entry, premium had caught up enough to compensate the seller.
- **May 2020:** median IV change fell to the 1st percentile while RV deviation rose to the 99th percentile. The ratio reached 2.056 and the short leg lost $8,706. IV normalized before realized stress had fully subsided.
- **November 2020:** median IV change was at the 93.8th percentile and the short leg lost $4,621, but the broader level and RV readings were not uniformly extreme.

[Period comparison](../data/phase4/e_entry_state_period_summary.csv)

## Implication for a future gate

The target is not a generic high-volatility state. A useful gate must identify **underpriced stress**: entry premium that is insufficient relative to the conditional distribution of the next holding-period payoff.

The March and May episodes may require different warnings. An acute signal must capture new tail information before it appears in trailing RV; a persistence signal must detect when IV has fallen but realized stress remains elevated. Candidate entry variables include selected-rank premium or raw IV relative to recent RV, the 1M–3M or 1M–6M term structure, 25-delta risk reversal and butterfly, and global risk-off or funding shocks.

These candidates were chosen after seeing the state results. Any combined signal or gate is another post-result extension and requires a separate written protocol fixing the variables, thresholds, treatment of unused vega and trading action before 2021–2025 is examined.
