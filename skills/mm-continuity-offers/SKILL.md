---
name: mm-continuity-offers
description: Design recurring-revenue offers that get customers to start and keep paying — Continuity Bonus (a valuable related bonus free for joining today), Continuity Discount (free time for committing, applied up front, at the end, spread, or after the first payments) and Waived Fee (a large start-up fee waived for a 12-month-plus commitment, owed on early exit). Use when revenue resets to zero every month, the owner wants a membership or subscription, customers stop after the first purchase, or asks "should I sell monthly or one-time". Checks fit, sets the one-time vs monthly price gap, terms and bulk-prepay upsell — outputs MM_CONTINUITY.md.
---

# Skill: Continuity Offers (continuity layer)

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

Sell once, get paid many times. Continuity trades ongoing value for ongoing payments until the customer cancels, and is usually the **last** offer in the sequence: a small monthly price wins more buyers than a large one-time price but brings little cash at first, so it works best after attraction, upsells and downsells have collected cash. Each continuity offer must do two jobs: get people to **start** and get them to **stay**.

Named patterns:
- **Continuity Bonus** — join today and receive a related bonus usually worth more than the first payment.
- **Continuity Discount** — commit today and receive free time.
- **Waived Fee** — month-to-month carries a large start-up fee; committing to a long term waives it, but leaving early makes it due.

## When to Use

- the customer gets value over time (service, supplies, access, community, software, content)
- revenue resets to zero each month
- customers buy once and disappear
- the owner is choosing between one-time and recurring pricing
- MM_UNIT_ECONOMICS.md shows the continuity slot empty

## Inputs

`output/OFFER.md`, `output/PRICING.md`, `output/MM_UNIT_ECONOMICS.md`, upstream upsell/downsell designs, or a description. Facts: what is delivered each period and its cost, current or planned monthly price, average tenure and churn if known, available bonuses, contract enforceability in this industry. Each a value or `unknown`.

## Core Outcome

- a fit verdict (ongoing value or not)
- the chosen pattern(s) and full terms as proposals
- the one-time vs recurring price relationship
- the bulk-prepay upsell made right after joining
- start and stay mechanics, cancellation design, and the 30-day and term effect

## Assistant Behavior

### 1. Fit check
If the value is delivered once (a one-day workshop), spreading its price is a payment plan, not continuity → `mm-payment-downsells`. If the value never ends but is sold for one flat price, continuity is probably missing. A standalone membership with nothing else to buy rarely works: plan at least one upsell alongside.

### 2. Choose the pattern

| Situation | Pattern |
|---|---|
| a related bonus exists (or can be made) that customers clearly want | Continuity Bonus |
| free time is cheap to give and contracts are enforceable or churn is moderate | Continuity Discount |
| results are slow (marketing, investing, weight loss) and a 12-month-plus term fits; high-ticket monthly service | Waived Fee |

The author prefers rewards (bonus, discount) and uses penalties (waived fee) where a traditional contract is normal.

### 3a. Continuity Bonus
1. Pick a bonus related to the core offer, ideally something already owned or already done (a starter program, setup, back catalogue, an extra feature).
2. Give it a believable value anchor (a real price it has sold for).
3. Lead with the bonus's benefits, state its stand-alone price, then show that joining today makes it free; stack two or three more bonuses if real.
4. Offer the choice: the bonus alone at a one-time price, or membership with the bonus free.
5. Price gap: the further the one-time price sits above the first month, the more people choose membership. The author's test table runs from about half choosing membership at roughly 1.33× to most choosing it near 2.66×; use it as a heuristic and a test plan, not a forecast.
6. Status titles by tenure (for example at 3, 6 and 12 months) can serve as low-cost bonuses.
7. Avoid unrelated bonuses that attract the wrong buyers and inflated values that lose trust.

### 3b. Continuity Discount
Decide how free time is applied:
- **up front** — free period first; suits enforceable contracts and low churn; gets customers but delays cash
- **at the end** — earned after every payment is made on time
- **spread** — the free value becomes a per-period reduction across the term
- **after the first one or two payments** — collects cash to cover acquisition and delivery first

Add free time to the term rather than taking it out of paid months (12 paid + 3 free, not 9 + 3). Front-loaded discounts convert more and churn more; back-loaded convert fewer and churn less. Decide the cancellation policy before launch (`mm-billing-retention`).

### 3c. Waived Fee
1. Month-to-month with a start-up fee of about 3–5× the monthly rate (the author's range; smaller 1.5–3× fees collect more cash because more people pay them), or the fee is waived with a 12-month-plus commitment.
2. Early exit makes the fee due; the customer acknowledges this in writing.
3. Frame the fee as set-up cost: short-term flexibility means the customer covers set-up; long commitment means the business does.
4. Drop the fee once the term is completed.
5. If more than about 5% of committed customers try to leave early, investigate the product; pricing should encourage staying, not trap people.

### 4. Bulk-prepay upsell
Right after someone joins, offer several periods paid up front with a free period added (for example "buy five, get one"). Even a small share accepting can lift 30-day cash materially; compute it from supplied figures. When the prepaid block ends, the customer renews into regular continuity.

### 5. Start-and-stay summary and 30-day effect
Show: first payment(s) inside 30 days, bonus cost, prepay cash (scenario take rate), expected tenure (unknown unless supplied).

## Output Format

```md
# MM_CONTINUITY.md

## 1. Fit Verdict

## 2. Chosen Pattern and Why

## 3. Terms (proposals)
- Monthly/period price, term, bonus or free time, fee, how applied

## 4. One-Time vs Recurring Price Relationship

## 5. Bulk-Prepay Upsell

## 6. Start and Stay Mechanics

## 7. 30-Day and Term Effect (scenarios labelled)

## 8. Proposals, Unknowns and Legal Checks
```

## Quality Rules

- No continuity without ongoing value.
- Bonus values must be real prices; no inflated anchors.
- Tenure, churn and choice splits stay unknown or labelled scenarios.
- Every term, fee and bonus is a proposal until the owner approves.
- Cancellation must stay simple to find and use; terms are disclosed before signup.

## Skill-Specific Evidence Rules

- Automatic renewal, contract terms, early-termination fees and free-trial conversion are regulated consumer terms in many places; flag them for legal review and never state compliance.
- Contribution per period is price minus delivery cost; lifetime value is not computed from an assumed tenure unless labelled a scenario.
