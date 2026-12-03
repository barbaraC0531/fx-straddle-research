# Raw IV and IV deviation on matched months

Method A buys the two lowest raw one-month IV straddles and sells the two highest. Method E makes the same four-position portfolio using each currency's current IV minus its expanding historical mean. Each position has USD 250 absolute vega per volatility point and the same modeled option bid–ask and financing treatment. The matched development sample covers the same 12 currencies and 96 expiry months. The later-period reconstruction uses the frozen Method E candidate universe, entry quotes, funding convention, calendar and pricing engine for all 60 months. Method E's reconstructed 240 trades reconcile to its published holdout trade ledger.

| Expiry months | Raw IV monthly mean, 95% CI | IV deviation monthly mean, 95% CI | Paired E − A monthly mean, 95% CI |
| --- | ---: | ---: | ---: |
| 2013–2020 development, 96 | −$99 [−$803, +$605] | +$1,016 [+$269, +$1,763] | +$1,115 [+$523, +$1,708] |
| 2021–2025 later period, 60 | +$732 [−$193, +$1,658] | +$785 [−$203, +$1,774] | +$53 [−$526, +$631] |
| 2013–2025 combined, 156 | +$221 [−$346, +$787] | +$927 [+$338, +$1,516] | +$707 [+$242, +$1,171] |

All values are USD monthly portfolio net P&L. Intervals are two-sided 95% Bartlett HAC(4) mean intervals with the finite-sample correction used in the Method E evaluation. The later-period paired difference has p = 0.858. Raw IV earned +$43,948 and Method E earned +$47,111 over those 60 months. The combined paired advantage totals +$110,251, of which +$107,088 arose during development. The combined row pools a signal-selection period with a later period already used for earlier raw-IV research; its interval does not correct for choosing Method E after reviewing development results.

Method E was the sole strategy in the frozen later-period economic test. The same-period raw-IV reconstruction and its paired inference were computed afterward as descriptive comparisons. For a client-facing investment assessment, the later-period E-minus-A interval includes zero, so the relative return advantage remains uncertain. Method E is a candidate for a controlled pilot because the premium–payoff rank ordering also reproduced in the later period, while actual trading costs and severe short-side losses need measurement.

The [aggregate statistics](../data/phase5/raw-iv-deviation-matched-inference.csv) are derived from the archived Phase 4 monthly P&L, the frozen Method E holdout candidate and trade ledgers, and the identical pricing code. The [Method E holdout uncertainty output](../data/phase5/reliability.json) independently matches the reconstructed mean and interval. Proprietary source quotes and trade-level ledgers remain in the project workspace.
