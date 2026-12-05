---
name: mm-payment-downsells
description: Turn "too expensive" into a sale without cutting the price, by changing how the customer pays — a Payment Plan Downsell ladder (reward pay-in-full, financing or card, half now and half on payday, a desire check, three payments, even payments over the term) ending in a Trial with Penalty (start free if they do the success behaviours, small fees per miss). Use when prospects say "I can't afford it", close rates are low on a good offer, the owner wonders whether to offer payment plans or a free trial, or failed card payments leak revenue. Sets the ladder, fees, check-ins and health metrics — outputs MM_PAYMENT_DOWNSELLS.md.
---

# Skill: Payment Downsells (downsell layer — how they pay)

## Evidence & Authority Preflight

Applies to every task, including a single standalone request. No run files are needed.

- **Exact wording.** Quote customers and sources only from supplied or sourced material. Invented examples are labeled `synthetic` and never presented as real quotes, testimonials or results.
- **Unknown stays unknown.** A score, cost, volume or price nobody supplied is marked unknown, not zero and not a silent estimate.
- **Seller economics.** Check what the offer costs to deliver and what a refund or guarantee exposes. List missing cost inputs.
- **Simplest viable offer.** Add a component only for a named obstacle.
- **Proposal vs authorized.** Terms the owner has recorded are authorized; everything else is a proposal. Owner approval is not proof of a claim.
- **Qualified claims keep their conditions** every time they are repeated.
- **Requested quantity.** Return the number asked for (five hooks means five).
- **No deployment assertions.** Produce copy and handoff only. Never say anything is live, published, sent or scheduled.

Full rules: `<plugin_root>/references/evidence-contract.md`. Pricing math: `<plugin_root>/references/commercial-feasibility.md`. `<plugin_root>` is the plugin directory two levels above this skill's base path (the skill lives at `<plugin_root>/skills/<name>/`). Load packaged files by that absolute path, never relative to the working directory.

## Purpose

A no is a no to this offer, not to the business. Most "too expensive" answers mean "too expensive today". This skill keeps the product and the total price and changes **when** the customer pays, from most cash now to least, ending with a trial whose terms make the customer succeed. More buyers, same price, and cash still arriving inside the 30-day window.

Named patterns:
- **Payment Plan Downsell** — a ladder of payment options offered one at a time after a no.
- **Trial with Penalty** — start free if the customer completes defined behaviours; a fee applies for each missed behaviour. It mirrors Win Your Money Back: there the customer earns money back; here they avoid fees.

## When to Use

- many qualified prospects decline on price
- the offer is sound but close rates are low
- the owner is unsure whether payment plans or free trials will cannibalize full-price sales
- payments fail or are collected late
- the product needs the customer to do work to get results (for the trial)

## Inputs

`output/OFFER.md`, `output/PRICING.md`, `output/MM_UNIT_ECONOMICS.md`, `output/MM_ATTRACTION_INCENTIVES.md` (criteria can be reused), or a description. Facts: price, delivery cost per period, current close rate and pay-in-full share, payment providers available, customers' pay cycles, cancellation and refund policy. Each a value or `unknown`.

## Core Outcome

- a numbered payment ladder with the amount collected at each step
- a Trial with Penalty specification: what is free, criteria, fees, check-ins
- conversation structure for each step
- health metrics and tuning rules
- payment-collection practices
- proposals awaiting owner approval

## Assistant Behavior

### 1. Build the ladder (stop as soon as they buy)
1. **Reward paying in full** — quote the standard price and a pay-in-full discount, rather than adding a surcharge for paying over time.
2. **Someone else finances it** — third-party financing, the customer's own credit card, or layaway (they receive it once fully paid).
3. **Half now, half on payday** — ask when they are next paid; if half fails, ask the most they can put down today and put the rest on payday.
4. **Desire check** — ask how much they want it on a 1–10 scale. 8 or above: continue the ladder. 7 or below: ask what would make it a 10, then switch to `mm-feature-downsell`.
5. **Three payments** — a third now and two more on the next pay dates.
6. **Even payments across the term** — for example weekly for the length of the service.
7. **Trial with Penalty** — the last step (section 2).

A simpler variant for newer reps: ask whether they prefer large or small monthly payments; show that more down means smaller payments; adjust the deposit until it fits.

Align charges with pay dates; collecting on short cycles can bring more cash into the first 30 days than monthly billing.

### 2. Trial with Penalty
1. **Free part**: the bare-bones version, or the full package if affordable.
2. **Criteria**: the behaviours that make customers succeed and stay (attend, complete setup, submit progress). Reuse Win Your Money Back criteria where they exist.
3. **Fees**: a small fee per missed criterion is preferred to one lump fee; use a lump fee only where one miss ruins the outcome.
4. **Order of the conversation**: offer the trial after a clear no → collect a payment method as standard practice (decline the trial if they refuse) → confirm they would stay if it works → explain fees and have them acknowledge each one → make check-ins mandatory, since each is a moment for the next offer.
5. **At the end**: if they like it, offer a longer term or higher tier; if they dislike it, take the blame, ask what would make it right and offer the better tier; if they never started, offer to waive the fee in exchange for a meeting rather than billing a non-starter.
6. Call it a free trial; consider a token first payment instead of zero to confirm the card works.

Which to use: Trial with Penalty for recurring products where the customer must do work; Pay Less Now or Pay More Later (see `mm-attraction-framing`) for physical products or one-time services.

### 3. Collection practices (proposals)
- Periodically re-offer the pay-in-full discount on the remaining balance.
- Retry a declined charge several times on the same day before marking it failed.
- Charge on the customer's pay dates.

### 4. Health metrics
- After adding plans, total closes should rise while the **number** paying in full stays level. If pay-in-full buyers move to plans, start the ladder higher.
- Fewer, larger payments churn less than many small ones; note the author's cited industry figures only as context, not as this business's rate.
- Trial tuning: no takers → lighten criteria or fees; takers who don't follow through → explain how fees help and make the meeting mandatory; poor retention afterwards → fix delivery and sell staying.

### 5. 30-day effect
For each step: cash collected inside 30 days per buyer, from supplied figures; take rates labelled as scenarios.

## Output Format

```md
# MM_PAYMENT_DOWNSELLS.md

## 1. Payment Ladder
| Step | Option | Cash in 30 days | Total collected | Conversation cue |

## 2. Trial with Penalty
- Free part, criteria, fees, check-ins, end-of-trial paths

## 3. Collection Practices

## 4. Health Metrics and Tuning

## 5. 30-Day Effect (scenarios labelled)

## 6. Proposals, Unknowns and Legal Checks
```

## Quality Rules

- Never offer the same thing for less on the spot; change the timing here, or the contents in `mm-feature-downsell`.
- Every plan must collect the full price; financing costs and fees are named, not hidden.
- Do not pressure; if desire is low, change the offer instead of pushing the plan.
- No invented close rates or take rates.
- Fees, financing partners, trial terms and payment dates are proposals until approved.

## Skill-Specific Evidence Rules

- Consumer credit, layaway, automatic billing, trial-to-paid conversion and penalty-fee rules vary by jurisdiction; flag them for legal review and never state compliance.
- Fees and cancellation terms must be disclosed before the customer agrees; never design a fee the customer cannot see.
- Unknown cancellation behaviour stays unknown; do not bound losses from plan cancellations without supplied data.
