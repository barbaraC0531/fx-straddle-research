# BUS9811 Final Presentation Checklist

Updated: 2026-12-02

This is the short working checklist for finishing the presentation. Keep the main story focused on **IV ranking** and **IV deviation (Method E)**. Do not reopen discarded strategy branches unless the group deliberately changes the research question.

## Must finish

- [ ] Confirm the presentation uses only IV ranking and IV deviation as the two strategy lines.
- [ ] Keep the development result and the 2021–2025 holdout result clearly separated.
- [ ] Add or finalize the **OOS validation** slide: Method E remains profitable in the holdout sample.
- [ ] Add or finalize the **Risk Anatomy** slide: the largest drawdowns are mainly short-volatility tail losses; long-side weakness sometimes compounds them.
- [ ] Add the final **Investment Assessment**: credible and economically interpretable evidence, but not a risk-free or production-ready strategy.
- [ ] Make sure the 2013–2025 combined result is labelled **full-sample descriptive**, not a new independent test.

## Optional — add if there is enough energy/time

- [ ] Add a compact **Gross-to-Net / Implementation Cost** panel or slide.

  Suggested numbers for the 2021–2025 holdout:

  | Item | USD |
  | --- | ---: |
  | Gross P&L | $67,806 |
  | Modeled option execution cost | −$20,695 |
  | Net P&L | **$47,111** |
  | Cost as a share of gross P&L | **30.5%** |

  Cost robustness:

  - Baseline modeled option cost is approximately **$86 per settled position**.
  - The strategy can absorb approximately **$196 of additional unmodeled cost per position** before holdout cumulative P&L reaches zero.
  - Total option cost at breakeven is approximately **$283 per position**, or **3.28×** the baseline modeled option cost.

  Suggested slide sentence:

  > We buy options at the ask and sell at the bid, with premium financing included. Holdout net P&L remains positive after modeled option execution costs and reaches breakeven only at 3.28× the baseline option cost.

  Required limitation/footer:

  > Prices are modeled from end-of-day bid/ask IV quotes rather than observed dealer fills. Forward bid–ask cost, margin funding, market impact, and dealer-specific slippage are not directly observed.

## Cost-language checks

- [ ] Do not call the option premium a transaction cost. Premium is part of the strategy cash flow.
- [ ] Call the bid–ask and premium-financing deduction **modeled option execution cost**.
- [ ] Do not describe the quotes as actual or guaranteed fills.
- [ ] Describe the $196-per-position figure as an **ex post additional cost budget**, not an estimate of actual omitted costs.
- [ ] If space is tight, retain the gross → cost → net bridge and the 3.28× breakeven; move the limitations into the slide footer or speaker notes.

## Final QA before submission

- [ ] All P&L labels specify gross or net.
- [ ] Development, holdout, and full-sample descriptive dates are visible.
- [ ] Currency and tail-risk concentration are acknowledged rather than hidden.
- [ ] Tables, charts, and spoken numbers agree with the final output files.
- [ ] No slide implies causal identification or live executable performance.


