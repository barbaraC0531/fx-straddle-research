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

## How E earned in the development sample

The fixed trade accounting gives an exact economic identity. At midpoint prices, the short straddle is the negative of the corresponding hypothetical long straddle. Method E's monthly gross P&L is therefore the subsequent USD-250-vega long-straddle outcome of ranks 1–2 minus the outcome of ranks 11–12. Across 2013–2020, that rank spread earned **$130,840 gross**. Modeled option execution cost was **$33,282**, leaving the reported **$97,558 net**. The long leg contributed $63,374 net and the short leg contributed $34,185.

To see what the ranking predicts, every eligible currency-month was repriced as the same hypothetical long straddle and grouped by its within-month IV-deviation rank. Each rank contains 96 observations. The average relationship is not perfectly monotonic rank by rank, but the endpoints and the full cross-sectional slope point in the same direction:

| Monthly cross-sectional outcome | Estimate per one-rank increase | HAC(4) t | Two-sided p |
| --- | ---: | ---: | ---: |
| Midpoint premium paid | +$35.13 | 2.45 | 0.014 |
| Terminal option payoff | −$11.26 | −0.42 | 0.672 |
| Payoff / midpoint premium | −0.0273 | −3.54 | 0.0004 |
| Gross long-straddle P&L | −$47.13 | −2.87 | 0.004 |
| Net long-straddle P&L | −$48.77 | −3.01 | 0.003 |

The direct ranks 1–2 minus ranks 11–12 comparison produced **$681.46 more gross P&L per hypothetical long trade** (HAC t = 3.68, p = 0.00023). High deviation ranks were associated with higher entry premiums, but not with larger subsequent terminal payoffs. In this sample, the premium difference was not compensated by realized payoff; that is the immediate cash-flow channel behind E's profitability. This is predictive ordering evidence, not proof of a behavioral mispricing or a causal risk premium.

![Hypothetical long-straddle outcomes by within-month IV-deviation rank](../figures/phase4-e-rank-outcome-profile.png)

E is still a **relative forced rank**. Three selected longs had non-negative deviations, and 55 selected shorts had non-positive deviations. Those exceptions earned positive aggregate P&L, so deviation's absolute sign is not the operative rule. The strategy buys the two lowest and sells the two highest readings even when all readings lie on the same side of zero.

The result is not eliminated by removing any one currency. The most demanding single-currency exclusion removed AUD and left $71,888 net with a 0.717 Sharpe. AUD, NZD, MXN and CAD contributed the most; DKK was the weakest aggregate contributor. These are dependence diagnostics, not alternative currency-selection rules.

[Cash-flow components](../data/phase4/e_component_attribution.csv) · [Rank outcome profile](../data/phase4/e_rank_outcome_profile.csv) · [HAC rank tests](../data/phase4/e_rank_ordering_hac_tests.csv) · [Forced-ranking exceptions](../data/phase4/e_forced_ranking_attribution.csv) · [Currency attribution](../data/phase4/e_currency_leg_attribution.csv) · [Leave-one-currency-out diagnostic](../data/phase4/e_leave_one_currency_out.csv)

### Why deviation differs from raw IV

The same 1,152 currency-month long-straddle outcomes were also ranked by raw IV, so this comparison holds the opportunity set and trade accounting fixed. Raw IV mainly orders persistent volatility levels: moving up one raw-IV rank increased midpoint premium by $184.86 (HAC p < 0.001), but subsequent terminal payoff increased by a nearly matching $181.41 (HAC p < 0.001). The resulting gross-P&L slope was only −$3.89 per rank (p = 0.805), and the low-two minus high-two gross spread was $117.73 per trade (p = 0.497).

IV deviation produced a different ordering. Premium rose by $35.13 per rank (p = 0.014), while subsequent payoff did not rise (−$11.26 per rank, p = 0.672). The corresponding gross-P&L slope was −$47.13 (p = 0.004), and the low-two minus high-two gross spread was $681.46 (p = 0.00023). Raw IV therefore identifies currencies whose options cost more and subsequently pay more; deviation identifies temporary premium variation that was not matched by payoff in this development sample. This distinction is descriptive and does not establish that the deviation wedge is an arbitrage rather than compensation for state-dependent tail risk.

[Raw-IV versus IV-deviation rank tests](../data/phase4/raw_iv_vs_deviation_rank_tests.csv)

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

As an ex-post diagnostic, reversing both sides of E in 2020—buying ranks 11–12 and selling ranks 1–2—would have earned $18,452 gross and $12,746 net after $5,706 of modeled option execution cost. The original E lost $18,452 gross and $24,159 net after a similar cost. The apparent reversal was asymmetric: long high-deviation positions earned $12,993 net, whereas short low-deviation positions lost $247. The reversed portfolio was positive in only six of twelve months and its annual profit was concentrated in March, May and November. This supports a 2020 failure of the high-deviation short assumption, not a stable instruction to reverse the whole factor or a claim that volatility strategies should not be used in crises.

[2020 method-side P&L](../data/phase4/2020_method_side_pnl.csv) · [Payoff-to-premium ratios by period](../data/phase4/2020_payoff_premium_by_period.csv) · [Original versus fully reversed E by month](../data/phase4/2020_e_original_vs_reversed_monthly.csv)

## Interpretation and boundary

The long-low-IV/short-high-IV trade does not predict spot direction. It assumes the option premium embedded in high IV will, on average, exceed the physical realized payoff and costs. A high historical IV rank or a high within-currency IV deviation need not mean that options are expensive relative to the risk actually about to realize. ATM IV can also compress information about jumps, skew, liquidity and crisis demand.

A subsequent fixed-variable diagnostic tested whether four simple entry-time common states—the median IV deviation, positive-deviation breadth, median one-month IV change and median 63-day RV deviation—identified bad short-leg months. None significantly predicted worse short P&L or a higher subsequent payoff/premium ratio. April 2020 was the decisive counterexample: the broad IV level and shock readings were at their sample maxima, yet the short leg earned $9,325 because premium had already caught up. March instead combined a sharp IV repricing with still-low lagged RV; May combined falling IV with persistently high RV. The relevant object is therefore underpriced stress, not high volatility by itself. [Entry-state methods and results](phase4-entry-state-diagnostic.md)

This result does not justify a regime filter, a full factor reversal or an all-weather claim. A future diagnostic may compare selected-rank premium with recent RV, term structure, risk reversal, butterfly and global tail information; relaxing the fixed two-per-side rule remains a separate extension. Neither may be fitted merely to exclude the known 2020 loss. No 2021–2025 Method E result should be inspected until a new user-authored protocol fixes the economic hypothesis, entry-time variables, estimation window, thresholds, treatment of unused vega and trading rule. The Phase 4 branch should remain separate from the paper replication and earlier prespecified robustness tests.
