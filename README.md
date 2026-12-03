# From Raw IV to Within-Currency IV Deviation in FX Straddles

## Current research question

**Does within-currency IV deviation identify a cross-sectional wedge between FX option premium and subsequent payoff, and under what entry-time states does that wedge fail?**

The project began as a replication and robustness study of the long-low-IV/short-high-IV FX straddle trade. Raw IV performed well in the original development sample but did not carry forward, and neither additional characteristics nor broader prespecified currency universes restored its earlier Sharpe. That decay led to the current question: raw IV mixes persistent volatility differences across currencies with temporary changes in option pricing. A later exploratory branch therefore compares raw IV with each currency's current IV relative to its own historical mean.

The current result is not a new paper replication. Methods C–E and the state analysis are AI-assisted, exploratory and post-result in important places. The 2013–2020 period is a development sample for this branch. After freezing Method E without adding a warning gate, we ran one retrospective evaluation over all 60 months from 2021 through 2025. Those years had already been examined for the earlier raw-IV benchmark, so this is a later-period holdout rather than a pristine untouched out-of-sample test.

## Current findings

### Strategy comparison

All five methods use the same 12 currencies over 96 development months from January 2013 through December 2020. Methods B–D trace how the historical P&L forecast changed as volatility signals were added or removed. The chart below tracks cumulative net P&L for all five methods and highlights the final IV-deviation rule (E).

| Method | Selection rule | Development net P&L | Annualized Sharpe | Maximum drawdown |
| --- | --- | ---: | ---: | ---: |
| A | Raw IV: long two lowest, short two highest | −$9,530 | −0.091 | $44,084 |
| B | Expanding mean net P&L by currency and trade side | +$56,054 | 0.491 | $27,566 |
| C | Currency-side history + IV deviation + 63-day realized volatility deviation | +$48,996 | 0.407 | $22,108 |
| D | Currency-side history + IV deviation, with the IV slope refitted | +$60,765 | 0.553 | $19,262 |
| E | Pure within-currency historical-mean IV deviation | **+$97,558** | **0.899** | $29,065 |

![Monthly cumulative net P&L for methods A–E from 2013 through 2020, with Method E highlighted](figures/phase4-methods-a-to-e-cumulative.png)

E beat A by $107,088 on the matched 2013–2020 months (HAC p = 0.00022). Method E was chosen after earlier results were reviewed, so this comparison is development evidence rather than multiple-testing-adjusted confirmation.

### Final 2021–2025 retrospective holdout

The unchanged Method E rule produced **+$47,111 net P&L** over 60/60 evaluable months and 240 settled positions. Annualized Sharpe was **0.848**, maximum drawdown was **$17,189**, 33 months were positive and four of five complete years were profitable. The long and short legs contributed +$23,998 and +$23,113 respectively.

![Cumulative net P&L of frozen Method E in the 2021–2025 retrospective holdout](figures/phase5-method-e-oos-cumulative.png)

The result remained positive at twice the modeled execution cost (+$26,417). Mean monthly net P&L was **+$785**, with a HAC(4) 95% interval of **−$203 to +$1,774** (two-sided p = 0.12). The noncircular six-month block-bootstrap 95% interval for total P&L was **−$15,948 to +$99,621**. MXN and CHF supplied about 79% of net P&L. The frozen rule met its prespecified positive-total economic criterion, while these intervals leave the expected return uncertain. [Detailed holdout results and files](results/phase5-final-method-e-oos.md)

On the same 12-currency, 60-month later-period panel, a retrospective raw-IV reconstruction earned +$43,948 versus Method E's +$47,111. The paired monthly E-minus-raw-IV difference was +$53, with a HAC(4) 95% interval of −$526 to +$631. This comparison does not establish a later-period return advantage for Method E. [Matched signal comparison](results/phase5-raw-iv-comparison.md)

### Final cross-period audit and risk anatomy

The final audit aligns the 2013–2020 development sample, the 2021–2025 retrospective holdout and the 2013–2025 full history. The combined full-history column is descriptive rather than a new independent test.

| Period | Months | Net P&L | Sharpe | Maximum drawdown | Modeled option cost |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2013–2020 development | 96 | +$97,558 | 0.899 | $29,065 | $33,282 |
| 2021–2025 holdout | 60 | +$47,111 | 0.848 | $17,189 | $20,695 |
| 2013–2025 full history, descriptive | 156 | +$144,669 | 0.880 | $29,065 | $53,976 |

All ten worst months carry the short-tail tag, and the short sleeve is the primary loss source in nine. Long-side underperformance compounds seven of the ten losses but is primary only in December 2021. Currency concentration crosses the 60% threshold in three, while none of the ten is cost-driven. Across all 60 negative months, the primary mode is short-tail in 33, long-side in 20 and cost-driven in seven; the seven cost-driven months lose only $1,205 in total.

Conditioning on the short sleeve's worst 10% of months in the full 2013–2025 history, the long sleeve earned money in 12 of 16 and offset **19.2%** of aggregate short losses. Both sleeves lost in four, and the long sleeve fully offset the short loss in one. The period-specific offset was 4.0% in development and 51.5% in the later period. This diagnostic was designed after the later-period results were observed and does not establish a reliable future tail hedge. [Conditional long-leg risk analysis](results/phase5-long-leg-risk.md)

![Worst Method E months decomposed into long and short legs](figures/final-cross-period-worst-month-leg-decomposition.png)

The mechanism ordering also survives: the premium-minus-payoff rank wedge is +$46 in development and +$52 in holdout, while hypothetical long-straddle net P&L declines by $49 and $54 per rank respectively. Holdout cumulative P&L reaches zero only when total modeled option execution cost rises to 3.28× baseline, equivalent to $196 of additional unmodeled cost per settled position. This is an ex post cost budget, not an estimate of actual omitted dealer costs.

[Final audit, interpretation and publication files](results/final-cross-period-audit.md)

### Why deviation differs from raw IV

Every one of the 1,152 eligible currency-months was repriced as the same hypothetical long straddle. Raw IV mainly identifies persistent volatility levels: moving up one raw-IV rank raised midpoint premium by $184.86 and subsequent payoff by a nearly matching $181.41. Its gross-P&L slope was only −$3.89 per rank (p = 0.805).

IV deviation generated a different ordering. Premium increased by $35.13 per rank (p = 0.014), while subsequent payoff did not increase (−$11.26, p = 0.672). Gross long-straddle P&L fell by $47.13 per rank (p = 0.004), and ranks 1–2 beat ranks 11–12 by $681.46 gross per trade (p = 0.00023). In this development sample, deviation identified temporary premium differences that were not matched by later terminal payoff. This is a cash-flow ordering result, not proof of behavioral mispricing or arbitrage.

E earned $130,840 before modeled option execution cost and $97,558 after $33,282 of cost. Its long leg contributed $63,374 net and its short leg $34,185. Removing any one currency leaves positive aggregate P&L; removing the largest contributor, AUD, leaves $71,888 and a 0.717 Sharpe. [Exact methods, provenance, mechanism and dependence diagnostics](results/phase4-ai-assisted-exploration.md)

![Hypothetical long-straddle outcomes by within-month IV-deviation rank](figures/phase4-e-rank-outcome-profile.png)

### What failed in 2020

E earned +$121,717 over 2013–2019 and then lost $24,159 in 2020. The high-deviation short leg supplied $20,569 of the annual loss: its terminal-payoff-to-mid-premium ratio rose from 0.806 before 2020 to 1.224 in 2020. The low-deviation long leg also lost $3,589, but its ratio of 0.959 was much closer to midpoint breakeven before execution cost.

A full reversal in 2020 would have earned $12,746 net, but the result was asymmetric. Buying high-deviation currencies earned $12,993; selling low-deviation currencies lost $247. The reversed portfolio worked in only six of twelve months and was dominated by March, May and November. The evidence therefore identifies a failure of the high-deviation short assumption, not a stable instruction to reverse the entire factor.

### A simple high-volatility gate does not explain the failure

The first entry-state diagnostic fixed four variables before running: the cross-sectional median IV deviation, the fraction of positive deviations, the median one-month IV change and the median 63-day RV deviation. None significantly predicted worse short-leg P&L or a higher subsequent payoff/premium ratio. Broadly high IV readings usually coincided with *better* short outcomes because premium had risen enough to compensate the seller.

The 2020 sequence illustrates the problem. March entered with a median IV change at the 96.9th sample percentile while lagged RV was still low; the short leg lost $14,907. At the April entry, both median IV deviation and IV change were at their sample maxima, yet the short leg earned $9,325 because premium had caught up. In May, IV had fallen sharply while RV deviation reached the 99th percentile; the short leg lost $8,706. “Do not short when volatility is high” would therefore miss some losses and remove the best 2020 short month.

The next economic object is **underpriced stress**, not high volatility by itself: whether premium on the selected high-deviation currencies is sufficient relative to their conditional tail payoff. Candidate entry information includes the IV-versus-recent-RV gap, absolute premium, term structure, 25-delta risk reversal and butterfly, and global risk-off or funding shocks. No gate, threshold or factor reversal has yet been selected. [Entry-state protocol, results and limitations](results/phase4-entry-state-diagnostic.md)

![Method E short-leg outcome versus four entry-time common FX state variables](figures/phase4-e-entry-state-vs-short-pnl.png)

## What the evidence currently supports

Within the 2013–2020 development sample, within-currency IV deviation predicts a cross-sectional wedge between entry premium and subsequent terminal payoff. The wedge is not present in the same way for raw IV, is not eliminated by removing one currency, and is vulnerable to rare short-volatility tail losses. The frozen rule remained economically profitable in the 2021–2025 retrospective holdout, including under doubled modeled cost, but its confidence interval spans zero and its profits remain concentrated. The present evidence therefore does **not** establish causal mispricing, an all-weather strategy, an executable regime gate or definitive out-of-sample profitability.

## How the research evolved

1. **Original benchmark:** replicate the raw-IV strategy and document its development profitability and later decay.
2. **Characteristic tests:** compare IV, long-term straddle momentum and illiquidity alone and in independent double/triple sorts.
3. **Prespecified robustness:** expand the universe and test a 6M-minus-1M IV slope; neither restores the original performance.
4. **Exploratory conditional models:** build currency-history, IV-deviation and RV-deviation methods A–C.
5. **Post-result ablations:** remove RV to form D, then isolate pure IV deviation as E.
6. **Mechanism analysis:** decompose E into premium, payoff, hedge P&L and execution cost; compare raw IV with deviation.
7. **Failure-state analysis:** examine 2020 and test simple entry-time common-volatility states before considering a gate.
8. **Freeze the tested rule:** retain Method E unchanged and do not add a warning gate selected from holdout outcomes.
9. **One-time later-period evaluation:** run all 60 months from 2021 through 2025 and report economic performance, cost sensitivity, uncertainty and currency concentration.

## Research origin and paper benchmarks

**The baseline strategy** comes from Fullwood, James and Marsh (2021), *Volatility and the Cross-Section of Returns on FX Options*. They buy low-IV and sell high-IV straddles. Their monthly comparison reports a mean long–short return of 42.53% on entry premium (Table 12). We apply their ranking rule to six USD pairs and measure the net dollar P&L of a vega-sized portfolio. [Paper and accepted manuscript](https://openaccess.city.ac.uk/id/eprint/24959/)

**The main paper for the three characteristics** is Zhang, So and Driouchi (2024), *Common Risk Factors in Cross-Sectional FX Options Returns*. They rank nine USD currencies each Wednesday over 2001–2022 and hold the straddles for one month. Of 38 characteristics tested individually, 22 produced significant long–short spreads. The three below explain much of that evidence. Each column gives a mean one-month spread in the indicated trading direction. [Paper, Tables 3–5 and online appendix Table A11](https://doi.org/10.1093/rof/rfae002)

| Characteristic | Long leg / short leg | On entry premium, one currency per side | On notional, one per side | On entry premium, two per side (A11) |
| --- | --- | ---: | ---: | ---: |
| IV | Low IV / high IV | +33.9 pp | +38.2 bp | +30.0 pp |
| Long-term straddle momentum (MOM) | Past winners / past losers | +60.1 pp | +63.0 bp | +39.9 pp |
| Illiquidity | Narrow IV spread / wide IV spread | +18.0 pp | +18.5 bp | +10.3 pp |

The authors tabulate low minus high for every signal. We reverse the sign of their MOM row to display winners minus losers. In Table A11, “two per side” widens the holdings selected by **one** ranking. In Table 7, the authors use the three separately constructed factor return series together in a regression. The other 19 significant strategies have statistically insignificant alphas after that adjustment. Our combination tests ask whether requiring each currency to pass multiple screens improves the trades. [Accepted manuscript, sections 3.1–3.3](https://kclpure.kcl.ac.uk/portal/en/publications/common-risk-factors-in-cross-sectional-fx-options-returns/)

## Single, double and triple sorts on the same 109 months

Every row below uses raw signal levels and the same expiry window, December 2006–December 2015. This is the window shared by every raw and trailing-z specification. Net P&L is cumulative USD after modeled option execution and premium financing. Sharpe uses all 109 months, including months spent in cash.

| Characteristics used to select holdings | Active months | Net P&L (USD) | Annualized Sharpe | Raw IV at the same monthly gross vega (USD) |
| --- | ---: | ---: | ---: | ---: |
| IV alone | 109 | +110,183 | 0.886 | +110,183 |
| MOM alone | 109 | −67,296 | −0.626 | +110,183 |
| Illiquidity alone | 109 | +25,385 | 0.164 | +110,183 |
| IV + MOM | 100 | +30,830 | 0.309 | +65,653 |
| IV + illiquidity | 109 | +77,959 | 0.628 | +111,556 |
| MOM + illiquidity | 105 | −5,125 | −0.047 | +89,873 |
| IV + MOM + illiquidity | 78 | +27,955 | 0.311 | +42,993 |

IV + illiquidity led the combinations. When raw IV used that pair’s actual vega month by month, it earned $111,556, a $33,597 advantage. The estimated monthly difference for the pair versus matched IV was −$308, with a 95% HAC interval from −$759 to +$143. All 20 combinations trailed matched raw IV on both cumulative P&L and Sharpe in this sample. The raw MOM + illiquidity result was close enough to zero that reversing the ticker tie-break changed its sign.

Each signal can also be ranked by its **trailing z-score**. We compare the current reading with the same currency’s preceding 12 monthly readings, then rank the six currencies. This can change which currencies qualify. Standardizing across the six currencies on the same date preserves their ordering. The full results cover six single-signal specifications, twelve two-signal specifications and eight three-signal specifications. [All 26 results, including active months and matched-IV Sharpe](results/characteristic-sorts.md)

### How a double sort changes the trade

- **Single sort.** Rank all six currencies on one characteristic. Buy the best two and sell the worst two. Low IV, high MOM and a narrow IV spread are favorable in their respective rankings.
- **Independent double sort, used here.** Rank all six separately on each of two characteristics. Buy the intersection of their favorable halves (top three in both rankings). Sell the intersection of their unfavorable halves (bottom three in both). Swapping the order of the signals gives the same holdings. Splitting capital between two standalone portfolios would keep trades that qualify on only one signal. A *sequential* double sort would form groups on the first signal and re-rank currencies **within** each group on the second. We report results for the independent rule.
- **Triple sort.** Apply the same intersection to all three rankings. If either side is empty, both sides stay in cash. When both sides qualify, each side has equal total vega, capped at $500 per volatility point, with at most $250 per currency. This explains why portfolios can trade in the same month at different sizes.

For the **December 2006 expiry**, the three lowest-IV currencies at entry were HKD, CAD and MXN. The three narrowest IV spreads belonged to JPY, CAD and CHF. **CAD** qualified for both long screens, and **SEK** was the only currency in both short screens. The double sort bought CAD and sold SEK at $250 vega each. Adding MOM kept CAD eligible but removed SEK from the short side. The triple sort held cash that month.

## Single characteristics over the longer 121-month window

All three signals were available from December 2005 through December 2015, measured by expiry. P&L is in USD after modeled option bid–ask execution and premium financing. Each portfolio uses the same USD vega budget.

![Cumulative net P&L of the IV, momentum and illiquidity portfolios from December 2005 through December 2015](figures/cumulative-pnl.svg)

| Monthly sort | Buy | Sell | Cumulative net P&L | Annualized Sharpe |
| --- | --- | --- | ---: | ---: |
| Implied volatility | Lowest IV | Highest IV | +112,602 | 0.84 |
| Straddle momentum | Past winners | Past losers | −70,744 | −0.62 |
| Illiquidity | Narrowest IV spreads | Widest IV spreads | +29,760 | 0.18 |

### Why the return denominator matters

On the same momentum holdings, the winners’ subsequent return per dollar of entry premium exceeded the losers’ by **12.8 percentage points** on average. On equal forward notional, winners paid **68.2 basis points** more at expiry but cost **82.5 basis points** more upfront. The spread on notional was **−14.3 basis points**. Both comparisons use unhedged straddles at entry mid premiums. The dollar P&L in the table uses executable quote sides, a hedge and equal vega per position.

Zhang, So and Driouchi report a **+39.9 percentage point** momentum spread on premium with two currencies per side (online appendix, Table A11). They rank nine currencies weekly. The different currency sets, formation frequencies and lookbacks leave the source of the gap open. [Paper and online appendix](https://doi.org/10.1093/rof/rfae002) · [Authors’ factor data](https://raymondhyso.com/research)

### Which currencies contributed to raw IV profits?

Over all 131 development months (February 2005–December 2015), MXN earned **$79,404**, or **76.3%** of the portfolio’s $104,054 net profit. JPY contributed another 20.9% and CAD 15.0%, while HKD reduced total profit by $11,559. Leadership varied by year. JPY contributed the most in 2007 and 2013, and CAD led in 2015. [Long and short positions, annual net P&L and annual contribution shares for all six currencies](results/in-sample-currency-attribution.md)

### How well did raw IV carry forward?

On its full development period (February 2005–December 2015, 131 months), raw IV earned **USD 104,054** with a **0.72 Sharpe**. Applying the same rule over January 2016–December 2025 (120 months) earned **USD 1,013** with a **0.01 Sharpe**. This later period had already been inspected for the baseline. The momentum and illiquidity comparisons use development data only.

### Does a broader currency universe help?

The universe definitions were recorded before the additional currency returns were evaluated. Every row keeps the raw-IV direction, two positions per side, USD 250 vega per position, option bid–ask execution and the original pricing assumptions.

| Universe | Development months | Development P&L | Development Sharpe | Later months | Later P&L | Later Sharpe |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Original six | 131 | +104,054 | 0.72 | 120 | +1,013 | 0.01 |
| Paper nine | 123 | +50,158 | 0.36 | 120 | +17,483 | 0.16 |
| G10 excluding USD | 131 | +29,236 | 0.20 | 120 | +19,184 | 0.17 |
| Paper nine plus MXN and HKD | 123 | +89,155 | 0.61 | 120 | +20,274 | 0.16 |

The expanded universes do not restore the original development performance after 2015. The eleven-currency result also remains concentrated: MXN contributed about **USD 70,975** over the full sample, while HKD contributed about **negative USD 23,085**. Paper nine and the eleven-currency universe each omit eight months with unavailable USDDKK 1M IV; no observations are filled. [Definitions, results, limitations and next steps](results/phase3-prespecified-universes.md)

### Current status and next steps

The Bloomberg collection and values-only QA for 1M IV, spot, 1M forwards, 3M IV, 6M IV, 25-delta risk reversals and 25-delta butterflies are complete for the Phase 3 pack. The original-six Phase 3 implementation exactly reconciles 251 months and 1,004 trades to the archived model.

Common-month paired universe comparisons with HAC inference, currency-concentration diagnostics, transaction-cost breakevens and the prespecified 6M-minus-1M IV slope test are complete. Phase 4 now includes exact cash-flow reconciliation, rank-outcome tests, raw-IV-versus-deviation comparisons, currency deletion diagnostics, the 2020 reversal counterfactual and the first entry-state diagnostic. The state result rejects a simple “high volatility means stay out” interpretation; the next mechanism question is whether option-surface and underlying information can identify underpriced stress without fitting a rule merely to exclude 2020.

Phase 4 remains an AI-assisted exploratory branch with an explicit provenance record and does not revise the status of the earlier prespecified tests. Any new gate must be written and approved before examining Method E over 2021–2025. Detailed Batch C/NDF conventions and executable 25-delta wing pricing remain deferred until a tail-signal protocol establishes that they are required.

The nine-slide final presentation draft is also complete. It keeps the proposal's visual style and tells the result as a robustness-and-decay study rather than a profitable-strategy claim. [Presentation sequence, required caveats and remaining work](results/final-presentation-outline.md)

### Did the IV factor decay?

The public nine-currency FIV factor declined by an estimated **3.03 percentage points per year** over 2001–2022 (HAC t = −4.35). Its mean fell from **44.25 pp** in the original sample through September 2016 to **8.11 pp** afterward; the estimated change was −36.14 pp (HAC t = −3.84). Our six-currency implementation fell from **$794 per month** in development to **$8 per month** after 2015, although the estimated change just missed the conventional 5% threshold (HAC t = −1.89, p = 0.059). On the common 2006–2022 interval, both premium-return series had statistically negative trends.

The currency attribution shows that most of the six-pair deterioration came from the short-high-IV side. MXN short profit per selected trade fell from **$1,028 to $130** as average premium received declined and average expiry payoff increased. JPY short also weakened, while HKD remained a persistent loss on the long-low-IV side. These are retrospective diagnostics, not a new currency-selection rule. The 2016–2025 period has already been inspected and is not an untouched holdout. [Methods, tests, currency-side attribution and limitations](results/iv-factor-decay.md)

## Portfolio construction

- The original benchmark uses USD/CAD, USD/CHF, USD/HKD, USD/JPY, USD/MXN and USD/SEK. The Phase 4 universe contains AUD, CAD, CHF, DKK, EUR, GBP, HKD, JPY, MXN, NOK, NZD and SEK against USD. Each European straddle combines a call and put struck at the one-month forward and held to a next-month-end expiry proxy.
- Raw IV uses the one-month ATM midpoint. Illiquidity uses ask IV less bid IV. Momentum sums the nine most recent unhedged straddle returns whose expiries strictly precede entry. The underlying raw-IV sort follows [Fullwood, James and Marsh (2021)](https://doi.org/10.1016/j.jfineco.2021.04.030).
- Method E subtracts each currency's past-only annual-fold mean IV, ranks the 12 deviations and buys ranks 1–2 while selling ranks 11–12. It is a relative forced rank: it always selects four currencies even when deviations do not cross zero.
- Each single-signal and Phase 4 portfolio holds four positions at USD 250 vega per volatility point. The double and triple sorts scale exposure to the number of eligible names as described above. Longs pay ask and shorts receive bid. An initial forward delta hedge is held through expiry. Returns use USD 1 million of fixed reference capital. The model omits forward execution spreads and margin costs.

## Reproduce the reported results

Run `python analyze.py` with Python 3.9 or later for the longer single-signal comparison, raw-IV follow-up and momentum spreads. Run `python analyze.py --sorts` to also calculate all 26 common-window portfolios and their exposure-matched IV benchmarks. Run `python analyze.py --universes` for the four prespecified Phase 3 universe results. Run `python analyze.py --phase3-robustness` for the 6M-minus-1M slope and matched raw-IV table. For the chart, install Matplotlib and run `python analyze.py --plot`. [Single-signal monthly P&L](data/monthly_pnl.csv) · [Monthly net P&L and gross vega for all 26 sorts](data/monthly_sorts.csv) · [Prespecified-universe monthly P&L](data/prespecified_universe_monthly_pnl.csv) · [TSIV monthly paired P&L](data/phase3_6m_slope_monthly_pnl.csv)

The single-signal file rounds P&L to cents and momentum spreads to four decimals. Empty observations mark unavailable or unevaluated results. The 26-sort file retains the calculated portfolio P&L and exposure for each month. Repricing the underlying trades requires separate access to the historical IV bid/ask, spot, one-month forward and USD funding inputs.

The decay study publishes only derived, aggregate outputs: [annual strategy statistics](data/iv_factor_decay/annual_strategy_statistics.csv), [trend and fixed-split tests](data/iv_factor_decay/decay_and_trend_tests.csv), [segment mean tests](data/iv_factor_decay/segment_mean_statistics.csv), [currency-period comparison](data/iv_factor_decay/currency_period_side_comparison.csv), and [currency-year-side attribution](data/iv_factor_decay/currency_year_side_attribution.csv). Phase 4 likewise publishes only [aggregate strategy, annual, mechanism, reversal and state-diagnostic tables](data/phase4/). Proprietary Bloomberg inputs, candidate scores and trade-level ledgers are not included.
