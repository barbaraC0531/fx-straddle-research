# Which characteristics help select FX straddles?

Does ranking currencies by past straddle returns or by the width of the option bid–ask spread improve on a simple implied-volatility (IV) trade? Does the raw-IV rule become more robust when the currency universe expands? We test each characteristic on its own, each of the three pairs of characteristics, all three together, and four prespecified currency universes in monthly portfolios of one-month FX straddles.

**Raw IV alone earned the highest net P&L and Sharpe in the development comparison.** Buying low-IV straddles and selling high-IV straddles earned $110,183 over the 109 months shared by all specifications. Adding a bid–ask spread screen earned $77,959. The same standalone IV rule earned just $1,013 over the subsequent ten years. Broader prespecified universes earned positive later-period P&L, but their later Sharpe ratios remained between 0.16 and 0.17.

**A prespecified 6M-minus-1M IV slope did not rescue the strategy.** The slope portfolio earned positive development P&L in all four fixed universes, but none of its paired differences versus raw IV was statistically significant. From 2016 through 2025, all four slope portfolios had negative P&L while the matched raw-IV portfolios were positive. [Slope, common-month, concentration and cost evidence](results/phase3-6m-slope-and-robustness.md)

**A later Phase 4 branch is exploratory and AI-assisted.** It replaces the fixed raw-IV sort with currency-specific historical-P&L forecasts and within-currency IV/RV deviations. The exact conditional-P&L specification and its 63-day RV choice were proposed by the coding assistant, not derived from either benchmark paper. After observing the initial A/B/C results, signal-contribution diagnostics motivated post-result ablations D and E. Pure IV deviation E earned $97,558 over 2013–2020, but its advantage over the independently refitted currency-history-plus-IV model D was not statistically significant (HAC p = 0.249), and 2020 produced a $24,159 loss. On the same currency-month outcomes, raw IV ordered higher premiums together with nearly matching higher payoffs and had no significant P&L slope; deviation ordered higher premiums without higher subsequent payoffs, producing a $681 low-minus-high gross spread per trade (HAC p = 0.00023). Fully reversing E in 2020 would have earned $12,746 net, but the gain came from buying high-deviation currencies; selling low-deviation currencies lost slightly, and the reversal worked in only six months. Treat these results as hypothesis-generating, not as a prespecified strategy test or a fitted regime rule. [Methods, provenance, raw-versus-deviation evidence and 2020 diagnostic](results/phase4-ai-assisted-exploration.md)

## Research papers and benchmarks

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

Common-month paired universe comparisons with HAC inference, currency-concentration diagnostics, transaction-cost breakevens and the prespecified 6M-minus-1M IV slope test are complete. Phase 4 is preserved separately as an AI-assisted exploratory branch with an explicit provenance record; it does not revise the status of the earlier prespecified tests. Any new rule intended for confirmatory evaluation must be written and approved before examining 2021–2025. Detailed Batch C/NDF conventions and executable 25-delta wing pricing remain deferred because they are not required for the four fixed universes.

The nine-slide final presentation draft is also complete. It keeps the proposal's visual style and tells the result as a robustness-and-decay study rather than a profitable-strategy claim. [Presentation sequence, required caveats and remaining work](results/final-presentation-outline.md)

### Did the IV factor decay?

The public nine-currency FIV factor declined by an estimated **3.03 percentage points per year** over 2001–2022 (HAC t = −4.35). Its mean fell from **44.25 pp** in the original sample through September 2016 to **8.11 pp** afterward; the estimated change was −36.14 pp (HAC t = −3.84). Our six-currency implementation fell from **$794 per month** in development to **$8 per month** after 2015, although the estimated change just missed the conventional 5% threshold (HAC t = −1.89, p = 0.059). On the common 2006–2022 interval, both premium-return series had statistically negative trends.

The currency attribution shows that most of the six-pair deterioration came from the short-high-IV side. MXN short profit per selected trade fell from **$1,028 to $130** as average premium received declined and average expiry payoff increased. JPY short also weakened, while HKD remained a persistent loss on the long-low-IV side. These are retrospective diagnostics, not a new currency-selection rule. The 2016–2025 period has already been inspected and is not an untouched holdout. [Methods, tests, currency-side attribution and limitations](results/iv-factor-decay.md)

## Portfolio construction

- The six pairs are USD/CAD, USD/CHF, USD/HKD, USD/JPY, USD/MXN and USD/SEK. Each European straddle combines a call and put struck at the one-month forward and held to a next-month-end expiry proxy.
- Raw IV uses the one-month ATM midpoint. Illiquidity uses ask IV less bid IV. Momentum sums the nine most recent unhedged straddle returns whose expiries strictly precede entry. The underlying raw-IV sort follows [Fullwood, James and Marsh (2021)](https://doi.org/10.1016/j.jfineco.2021.04.030).
- Each single-signal portfolio holds four positions at USD 250 vega per volatility point. The double and triple sorts scale exposure to the number of eligible names as described above. Longs pay ask and shorts receive bid. An initial forward delta hedge is held through expiry. Returns use USD 1 million of fixed reference capital. The model omits forward execution spreads and margin costs.

## Reproduce the reported results

Run `python analyze.py` with Python 3.9 or later for the longer single-signal comparison, raw-IV follow-up and momentum spreads. Run `python analyze.py --sorts` to also calculate all 26 common-window portfolios and their exposure-matched IV benchmarks. Run `python analyze.py --universes` for the four prespecified Phase 3 universe results. Run `python analyze.py --phase3-robustness` for the 6M-minus-1M slope and matched raw-IV table. For the chart, install Matplotlib and run `python analyze.py --plot`. [Single-signal monthly P&L](data/monthly_pnl.csv) · [Monthly net P&L and gross vega for all 26 sorts](data/monthly_sorts.csv) · [Prespecified-universe monthly P&L](data/prespecified_universe_monthly_pnl.csv) · [TSIV monthly paired P&L](data/phase3_6m_slope_monthly_pnl.csv)

The single-signal file rounds P&L to cents and momentum spreads to four decimals. Empty observations mark unavailable or unevaluated results. The 26-sort file retains the calculated portfolio P&L and exposure for each month. Repricing the underlying trades requires separate access to the historical IV bid/ask, spot, one-month forward and USD funding inputs.

The decay study publishes only derived, aggregate outputs: [annual strategy statistics](data/iv_factor_decay/annual_strategy_statistics.csv), [trend and fixed-split tests](data/iv_factor_decay/decay_and_trend_tests.csv), [segment mean tests](data/iv_factor_decay/segment_mean_statistics.csv), [currency-period comparison](data/iv_factor_decay/currency_period_side_comparison.csv), and [currency-year-side attribution](data/iv_factor_decay/currency_year_side_attribution.csv). Phase 4 likewise publishes only [aggregate strategy, annual, comparison and diagnostic tables](data/phase4/). Proprietary Bloomberg inputs, candidate scores and trade-level ledgers are not included.
