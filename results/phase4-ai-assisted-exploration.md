# Phase 4: AI-assisted exploratory branch

## Status and provenance

This branch is **exploratory, post-result in important places, and AI-assisted**. It must not be described as a prespecified replication or as a strategy independently designed by the student.

The research conversation began with a user question: does the apparent IV effect mainly reflect persistent differences among currencies? The coding assistant converted that question into a conditional-P&L model with currency-side historical means, within-currency IV and 63-day realized-volatility deviations, annual expanding-window estimation and portfolio optimization. Those operational choices are substantive research-design decisions. They are not in Zhang, So and Driouchi (2024), and the 63-day RV window was not established as optimal.

The actual sequence was:

1. Freeze and run A/B/C over January 2013–December 2020.
2. After seeing C, the user requested a contribution diagnostic. Holding the annual C coefficients fixed, signals were switched on sequentially and positions reselected. Starting from B at $56,054, adding IV contributed about +$10,152 and then adding RV contributed about −$17,210, ending at C's $48,996. This decomposition is order-dependent and is not a formal causal attribution.
3. The user asked to remove RV. Method D was then run as a new IV-only model with fresh annual coefficients. D was therefore a post-result ablation, not the original Stage 1 specification.
4. The user next requested IV deviation on its own. Method E was then run as a second post-result ablation.
5. The 2020 long/short and macro analysis was performed after observing E's path and is an ex-post diagnostic, not a trading rule.

[Machine-readable provenance record](../data/phase4/research_provenance.csv)

## Exact methods

All methods use the same 12-currency opportunity set: AUD, CAD, CHF, DKK, EUR, GBP, HKD, JPY, MXN, NOK, NZD and SEK. Each selected position has USD 250 absolute vega per volatility point. Validation covers 96 expiry months from January 2013 through December 2020. Training is expanding and uses only labels available before the first entry of each expiry-year fold.

### A — Raw IV benchmark

Rank the 12 currencies by current 1M ATM IV midpoint. Buy the two lowest-IV straddles and sell the two highest-IV straddles.

### B — Currency-history benchmark

For each currency and side, forecast the next trade's net P&L with that currency-side's expanding historical mean. Select two longs and two shorts, all distinct, to maximize total forecast P&L.

### C — Currency history + IV deviation + RV deviation

For currency `i`, side `s` and month `t`:

```
forecast_C(i,s,t)
  = historical_mean_PnL(i,s)
  + beta_IV(s) * [IV(i,t) - historical_mean_IV(i)]
  + beta_RV(s) * [RV63(i,t) - historical_mean_RV63(i)]
```

The two slopes are estimated separately for long and short positions using within-currency demeaned OLS and are shared across currencies. The currency-side P&L means act as fixed effects. Current IV and RV update monthly; slopes are refit annually. The portfolio maximizes the sum of the four side-specific P&L forecasts subject to two longs, two shorts and four distinct currencies.

C does **not** contain A's fixed raw-IV ranking. With currency fixed effects, writing IV as a deviation from its currency mean is an interpretation of the same linear model, not by itself a new economic characteristic. C can change holdings because currency intercepts differ, RV is included, long and short slopes are estimated separately, and the ranking object is predicted P&L.

### D — Currency history + IV deviation

D removes RV from C and independently re-estimates a fresh IV-only slope for each side and annual fold:

```
forecast_D(i,s,t)
  = historical_mean_PnL(i,s)
  + beta_IV_only(s) * [IV(i,t) - historical_mean_IV(i)]
```

Because D re-estimates the slope, its $60,765 result is not the same object as the sequential diagnostic's approximately $75,767 B-plus-IV counterfactual using C's retained coefficients.

### E — Pure within-currency historical-mean IV deviation

Compute:

```
IV_deviation(i,t) = IV(i,t) - historical_mean_IV(i)
```

Buy the two lowest deviations and sell the two highest deviations. E contains no historical-P&L forecast and no RV signal. This is our extension; it is not the paper's `dIV`, which is the first weekly difference in IV.

## Aggregate results

| Method | Description | Net P&L | Annualized Sharpe | Maximum drawdown |
| --- | --- | ---: | ---: | ---: |
| A | Raw IV | −$9,530 | −0.091 | $44,084 |
| B | Currency history | +$56,054 | 0.491 | $27,566 |
| C | Currency history + IV deviation + RV deviation | +$48,996 | 0.407 | $22,108 |
| D | Currency history + IV deviation | +$60,765 | 0.553 | $19,262 |
| E | Pure within-currency IV deviation | +$97,558 | 0.899 | $29,065 |

E beat A by $107,088 over the 96 matched months (HAC p = 0.00022). The incremental evidence relative to the model from which it was derived is much weaker: E exceeded D by $36,793, but the paired monthly difference was not statistically significant (HAC p = 0.249). D exceeded B by only $4,712 (HAC p = 0.845). These comparisons do not correct for the fact that D and E were selected after examining earlier results.

[Strategy summary](../data/phase4/strategy_summary.csv) · [Annual P&L](../data/phase4/annual_net_pnl.csv) · [Paired comparisons](../data/phase4/paired_comparisons.csv)

## What failed in 2020

E earned positive annual P&L in every year from 2013 through 2019, then lost $24,159 in 2020. Raw IV A lost $33,098 in 2020. The damage was concentrated in short-volatility positions:

| Method | Long leg | Short leg | Total |
| --- | ---: | ---: | ---: |
| A | −$406 | −$32,691 | −$33,098 |
| B | +$22,468 | +$3,967 | +$26,435 |
| C | +$15,584 | −$21,235 | −$5,651 |
| D | +$20,432 | −$17,106 | +$3,327 |
| E | −$3,589 | −$20,569 | −$24,159 |

For E's short leg, the absolute realized-payoff-to-mid-premium ratio rose from 0.806 in 2013–2019 to 1.224 in 2020. The cheap-volatility long leg also stopped offsetting losses: its ratio fell from 1.243 to 0.959. NOK and MXN supplied the largest short-side losses. A single March 2020 MXN short lost about $14,565, approximately 60% of E's annual loss.

During that holding window Brent fell about 71%, VIX peaked at 82.69 and the broad U.S. dollar index rose 4.14%. E short-leg P&L had a −0.289 correlation with the holding-period VIX peak shock in the full sample, but +0.058 before 2020 and +0.037 after excluding March 2020. The evidence therefore looks more like a rare nonlinear tail-state failure than a stable linear VIX exposure.

[2020 method-side P&L](../data/phase4/2020_method_side_pnl.csv) · [Payoff-to-premium ratios by period](../data/phase4/2020_payoff_premium_by_period.csv)

## Interpretation and boundary

The long-low-IV/short-high-IV trade does not predict spot direction. It assumes the option premium embedded in high IV will, on average, exceed the physical realized payoff and costs. A high historical IV rank or a high within-currency IV deviation need not mean that options are expensive relative to the risk actually about to realize. ATM IV can also compress information about jumps, skew, liquidity and crisis demand.

The 2020 evidence motivates questions about forecast realized variance, common FX stress, tail exposure and no-trade regions. It does not by itself justify adding a fitted regime filter. No 2021–2025 result should be inspected until a new user-authored protocol fixes the economic hypothesis, variables, estimation window and trading rule. The Phase 4 branch should remain separate from the paper replication and earlier prespecified robustness tests.
