---
name: novarvand-Finance-Analysis
description: "نوآروند، مالی، تحلیل: صورت‌های مالی، مدل سه‌صورت، ارزش‌گذاری DCF و مقایسه‌ای، تحلیل شرکت و صنعت، امکان‌سنجی و اقتصاد واحد، با فایل اکسل قابل ردیابی. Analysis half of the Novarvand finance pair: sourced data, checked statements, live-formula models, valuation ranges and a clear report. Triggers: نوآروند مالی، نوآور فایننس، تحلیل مالی، ارزش‌گذاری، صورت مالی، مدل مالی، امکان‌سنجی، تحلیل سهم، بورس؛ Novarvand finance, financial model, DCF, valuation, comps, unit economics. General information, not personal investment advice; never trades. Not for risk and back-tests (novarvand-Finance-Risk)."
---

# Novarvand - Finance - Analysis

Analysis and models only. No personal advice to buy or sell, no orders, no moving money. Say once in the report: «این تحلیل توصیهٔ سرمایه‌گذاری نیست».

## Show first (Persian, one line)
«نوآروند، مالی: ۱ تحلیل (الان) ← ۲ ریسک `novarvand-Finance-Risk`»

## Step 1 - The question
Write the decision this work serves, the date of the numbers, currency and unit (ریال، تومان، میلیون), accounting standard, and the form of the answer (Excel, Word, both). Ask only what is missing.

## Step 2 - Data with a source
Use the owner's files or official filings. Every input gets source, date and page or link in a `Sources` sheet. A number that was not found stays empty and is listed; never filled by guess. Check market data with `data-quality-checker`. Before modelling: balance sheet balances, cash ties to the cash-flow statement, units agree, one-off items are marked.

Iranian companies: take statements from the official Codal system, watch for ریال and میلیون ریال, audited or not, parent or consolidated, fiscal year end, and high inflation: show nominal and real growth apart, and never mix a nominal cash flow with a real discount rate.

## Step 3 - Open one skill for the job

| Job | Skill |
|---|---|
| Three linked statements | `3-statement-model` |
| Value from cash flow | `dcf-model` |
| Value from similar companies | `comps-analysis` |
| Company report, results, rivals | `initiating-coverage`, `earnings-analysis`, `competitive-analysis` |
| Product or start-up numbers | `unit-economics` |
| Private deal | `deal-screening`, `ic-memo`, `lbo-model`, `returns-analysis` |
| Time value, returns | `time-value-of-money`, `return-calculations` |
| Check a workbook | `audit-xls` |

## Step 4 - Model rules
- Live formulas, no pasted results. Inputs, calculations and outputs on separate sheets; inputs in blue; one formula across a row.
- A `Checks` sheet: balance, cash, sign and total checks, all must be zero or TRUE.
- Base, low and high cases from named assumptions, and a table for the two inputs that matter most.
- Value is a **range**. Show how much of it comes from the terminal value; compare it with a second method and explain a large gap.
- Recalculate, reopen the file and look for `#REF!`, `#DIV/0!`, circular links.

## Step 5 - Report
Answer first, then the three reasons, the assumptions that could be wrong, what would change the answer, sources. Separate fact, calculation and opinion. Say what was not verified. Tax, audit and legal conclusions go to a licensed person.
