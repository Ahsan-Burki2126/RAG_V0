# Examples

Five questions run with `uv run ask.py "..."` on the PostHog handbook documents.
Each answer lists the chunks it cites (file#chunk-number).

## 1. How many days of paid time off do employees get?

**Answer:** The company offers unlimited time off, with an expectation of at least 25 days off a year, including national holidays.
**Cited chunks:** `people_time-off.md#0`
**Check:** chunk #0 states the "at least 25 days" expectation.

## 2. When are US employees paid?

**Answer:** US (PostHog Inc) employees are paid on the 15th and the last day of the month.
**Cited chunks:** `people_payroll.md#0`
**Check:** chunk #0 gives the 15th and last-day pay dates for the US.

## 3. What is the US 401k match?

**Answer:** PostHog matches up to 4% for the US 401k plan.
**Cited chunks:** `people_benefits.md#6`, `people_benefits.md#5`
**Check:** both chunks are from the 401k section and state the 4% match.

## 4. Can employees do paid side gigs?

**Answer:** Yes, paid or unpaid side gigs are fine if you are going above and beyond for the company, look after yourself, spend only a little time (a few hours a month), and it does not affect your work.
**Cited chunks:** `people_side-gigs.md#0`, `#1`, `#2`
**Check:** #0 says earning money on the side is OK, #1 says a few hours a month is acceptable, #2 says side gigs are fine if you are still doing great work.

## 5. What is the dress code? (correct refusal)

**Answer:** I don't know. The documents do not cover this question.
**Cited chunks:** none
**Why:** the best chunk scored 0.27, below the 0.35 cutoff, so the program refuses without calling the LLM. No document mentions a dress code.
