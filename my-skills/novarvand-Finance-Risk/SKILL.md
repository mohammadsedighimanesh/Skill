---
name: novarvand-Finance-Risk
description: "نوآروند، مالی، مدیریت ریسک: ریسک سبد و بازار (VaR، CVaR، نوسان، افت سرمایه)، تنوع، اندازهٔ موقعیت، نقدینگی، طرف مقابل، ریسک عملیاتی، سناریو و بک‌تست بدون سوگیری. Risk half of the Novarvand finance pair: defines losses that matter, measures with several methods, stress-tests, tests strategies honestly and writes a risk register. Triggers: مدیریت ریسک، ریسک سبد، ارزش در معرض خطر، بک‌تست، سناریوی بحران، تنوع سبد، نوسان؛ Novarvand risk, VaR, CVaR, drawdown, stress test, backtest, position sizing, risk register. Education and measurement, never personal advice or trading. Not for valuation (novarvand-Finance-Analysis)."
---

# Novarvand - Finance - Risk

Measures and explains. It does not tell the owner what to buy, sell or how much to hold, and never sends an order. Position-size tools are shown as arithmetic on rules the owner gave.

## Show first (Persian, one line)
«نوآروند، مالی: ۱ تحلیل `novarvand-Finance-Analysis` ← ۲ ریسک (الان)»

## Step 1 - What loss matters?
Whose money, over which time, in which currency, which loss is not bearable, which money is needed soon. Write it in the owner's words. Personal holdings stay in the owner's folder.

## Step 2 - Data
Dates, adjusted prices, missing days, splits, currency, fees. Check with `data-quality-checker`. State the number of observations; a 99% tail from 250 days rests on two or three points, so say it. Markets with a daily price limit or closed symbols (such as Tehran) show less movement than there is: add liquidity risk and do not trust the plain figure.

## Step 3 - Measure

| Question | Skill |
|---|---|
| Loss in ordinary and bad days: VaR, CVaR, drawdown, beta | `risk-metrics-calculation`, `historical-risk`, `forward-risk` |
| How restless is it now | `volatility-modeling` |
| Is it really spread out | `diversification`, `asset-allocation` |
| What if: crisis, rate, currency jump | `scenario-analyzer` |
| Can it be sold in time | `liquidity-management` |
| Will the other side pay | `counterparty-risk` |
| People, systems, process | `operational-risk` |
| Rules for size and stopping, from the owner's own limits | `position-sizer`, `drawdown-circuit-breaker`, `exposure-coach` |
| Did this rule really work | `backtest-expert`, `backtesting-frameworks`, `performance-metrics` |

Use at least two methods for a tail figure (history and a model) and show both. Give VaR always with CVaR, confidence, horizon, currency and the window used. Do not multiply by the square root of time without saying what it assumes. Correlations rise in a crisis: repeat the result with stressed correlations.

## Step 4 - Honest back-test
- Only information known at that moment; delisted symbols included; fees, spread, delay and size limits counted.
- Rules fixed before the final period is seen; that period is used once. Report how many variants were tried.
- Compare with simply holding. Show the worst period, not only the average.
- A very good result is first treated as a mistake and searched for leaks.

## Step 5 - Risk register and report

| ریسک | نشانهٔ هشدار | احتمال | اثر | کاهش | مسئول | تاریخ بازبینی |
|---|---|---|---|---|---|---|

Then: the one number to remember, three scenarios in money terms, what the model cannot see, and when to measure again. Excel keeps live formulas. Say once: «این سنجش توصیهٔ سرمایه‌گذاری نیست» and send personal decisions to a licensed adviser.
