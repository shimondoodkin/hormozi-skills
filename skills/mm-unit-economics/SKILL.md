---
name: mm-unit-economics
description: Measure whether a business's money model funds its own growth by comparing 30-day gross profit per new customer with customer acquisition cost (CAC). Use when ads "lose money", growth is cash-starved, payback takes months, someone asks "what is my money model", "can I afford more ads" or "how much can I spend to get a customer". Maps current offers to attraction / upsell / downsell / continuity, lists the customer's next problems, and names the first gap to fix — outputs MM_UNIT_ECONOMICS.md.
---

# Skill: Money Model Unit Economics (diagnosis layer)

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

Establish the one number a money model is judged by: **gross profit collected from a new customer in their first 30 days, compared with what it cost to acquire that customer.** When 30-day gross profit is at least CAC, the customer has paid for their own acquisition inside a normal credit-card billing cycle, so spend on acquisition can be recycled again and again ("client-financed acquisition"). When it is lower, growth needs outside cash and the business drifts toward the cut-ads / borrow / sell-equity spiral.

This skill moves the core lever of the book: **how much, how fast.** Customer value, how many customers you can afford, and how quickly you are paid back multiply each other, so a modest improvement in each compounds (two times on all three is roughly eight times the growth capacity).

## When to Use

- "Our ads lose money" / "we can't afford to advertise more"
- payback on a new customer takes months or years
- the owner does not know CAC or first-month profit per customer
- before designing any attraction, upsell, downsell or continuity offer
- to decide which offer type to fix first

## Inputs

Works standalone from a plain description. If present, it can read `output/OFFER.md` (what is sold), `output/PRICING.md` (proposed or approved prices) and any figures the owner supplies: ad spend, new customers per period, lead-to-customer rates, price, fulfillment cost, payment fees, repeat purchases inside 30 days, refund rate. Each input is a value or `unknown`.

## Core Outcome

- CAC with its arithmetic (or `unknown`, with the missing inputs named)
- gross profit per first purchase and per first 30 days, with the arithmetic
- the ratio 30-day gross profit ÷ CAC and the payback period
- an inventory of today's offers sorted into the four offer types
- a "next problem" chain: what the customer will need right after each purchase
- the first gap to fix and the downstream skill that fixes it

## Assistant Behavior

### 1. Collect the acquisition numbers
Extract spend per period, leads, show/booking rate, close rate and new customers. Compute:

> CAC = acquisition spend in the period ÷ new customers in the same period

If only cost per lead and close rate are known: CAC = cost per lead ÷ lead-to-customer rate. Never assume a rate; a missing one makes CAC `unknown`.

### 2. Collect the profit numbers
For each thing a new customer buys in their first 30 days: price, fulfillment cost, payment fee, commission and how many new customers buy it (take rate). Compute:

> Gross profit per item = price − direct delivery cost − payment fee − commission
> 30-day gross profit per new customer = Σ (gross profit per item × take rate inside 30 days)

Label every take rate as `measured`, `owner estimate` or `scenario`. Overhead is not part of gross profit; say so rather than mixing it in.

### 3. Compare and classify
Fill in:

> Right now, a new customer costs **[CAC]** to acquire and returns **[30-day GP]** gross profit in 30 days, a ratio of **[x]**. Payback takes about **[period]**.

| Ratio of 30-day GP to CAC | Reading |
|---|---|
| unknown | cannot judge; collect the named inputs first |
| below 1 | acquisition is financed by the owner's cash; growth stalls or needs capital |
| about 1 | self-funding, but with no margin of safety |
| above 1 | each customer funds the next with cash to spare; scale acquisition until the ratio falls |
| 2 or more | customers fund more than their own replacement; the cap becomes capacity and lead supply |

The thresholds are reading aids, not promises. Profit after overhead, tax and refunds is still unverified.

### 4. Inventory the offers by type
Sort everything sold today into: **Attraction** (gets the customer in, often free or discounted), **Upsell** (more or next, offered after a yes), **Downsell** (a cheaper or different option, offered after a no) and **Continuity** (recurring payments). Empty slots are opportunities, not failures. Any single type can stand alone and in any order.

### 5. Map the customer's next problems
Walk the customer's first 30 days and list each problem they hit right after buying (the rental-counter pattern: upgrade, late return, insurance, fuel). For each: when they notice it, what would solve it, and whether the business sells that solution today.

> Right after a customer buys **[X]**, they usually run into **[problem]**, which we could solve with **[offer]**.

### 6. Name the first gap and route it
- No affordable way to get customers, or CAC far above first-purchase profit → `mm-attraction-incentives` (Win Your Money Back, Giveaways) or `mm-attraction-framing` (Decoy, Buy X Get Y Free, Pay Less Now or Pay More Later)
- Customers buy once and stop, or leave money on the table → `mm-upsell-offers` (Classic, Menu) or `mm-anchor-rollover-upsells`
- Many prospects say no → `mm-payment-downsells` (how they pay) or `mm-feature-downsell` (what they get)
- Revenue resets to zero each month → `mm-continuity-offers`; leaky recurring revenue → `mm-billing-retention`
- Several gaps at once → `mm-build-money-model`; an existing model to check end to end → `mm-money-model-audit`

## Output Format

```md
# MM_UNIT_ECONOMICS.md

## 1. Inputs
| Input | Value | Source (supplied / estimate / scenario / unknown) |

## 2. CAC
- Arithmetic
- Result or unknown (missing inputs)

## 3. 30-Day Gross Profit per New Customer
| Item | Price | Direct cost | Fees | Gross profit | Take rate (label) | Contribution |
- Total and arithmetic

## 4. Goal Metric
- 30-day GP ÷ CAC, payback period, reading
- What this does not include (overhead, tax, refunds unknown)

## 5. Current Offers by Type
| Attraction | Upsell | Downsell | Continuity |

## 6. Next-Problem Chain
| After buying | Next problem | Possible offer | Sold today? |

## 7. First Gap and Route
- Gap, why it matters, skill to run next

## 8. Unknowns and Proposals
```

## Quality Rules

- Show every calculation; never present a ratio without its inputs.
- Gross profit is not net profit; never call it profit after costs that were not supplied.
- Keep cadences apart: a monthly fee is not a 30-day one-time payment.
- Do not invent a close rate, take rate or repeat rate. Use `unknown` or a labelled scenario.
- Never recommend more ad spend while the ratio is unknown or below 1 without saying the cash risk.
- Do not design offers here; route to the offer skills.
