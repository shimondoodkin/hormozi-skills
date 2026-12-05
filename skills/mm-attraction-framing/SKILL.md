---
name: mm-attraction-framing
description: Design price-framing attraction offers — Decoy Offer (a cheap stripped-down option shown beside a rich premium), Buy X Get Y Free (discounts reframed as free units or months) and Pay Less Now or Pay More Later (bill later with a conditional cancel right, or pay less today with bonuses). Use when the front-end offer is ignored, a free offer brings tyre-kickers, the owner asks "how do I advertise free without losing money", wants prepaid bundles, or a trial/demo needs to convert. Builds the contrast, framing tests and conversion path — outputs MM_ATTRACTION_FRAMING.md.
---

# Skill: Framing Attraction Offers (attraction layer)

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

Make the first purchase easy to say yes to by changing **how the price is framed**, not by giving the business away. Three named patterns:

- **Decoy Offer** — advertise a free or cheap basic option; when the lead engages, show it next to a far better premium option.
- **Buy X Get Y Free** — express a multi-unit or multi-month discount as free units, funded by a real base price.
- **Pay Less Now or Pay More Later** — let the customer start without paying and be billed full price once the promised result arrives (cancellable if conditions are met), or pay a smaller amount today with bonuses instead of the cancel right.

Lever moved: more first purchases per lead and more cash collected at the start.

## When to Use

- the current attraction offer gets clicks but few buyers
- a free offer attracts people who never buy
- the product can be sold in multiples or prepaid terms
- the result can be shown quickly and measured with a yes/no
- MM_UNIT_ECONOMICS.md says the first gap is attraction and incentives do not fit

## Inputs

A product description, or `output/OFFER.md`; optionally `output/MM_UNIT_ECONOMICS.md`, `output/PRICING.md`. Facts: the core and premium versions (or what a premium could include), unit price and delivery cost, typical customer tenure, show rate for free vs paid starts, how quickly a measurable result appears, cash reserves for prepaid delivery. Each a value or `unknown`.

## Core Outcome

- the chosen pattern(s) with reasons
- a decoy/premium contrast table, a free-unit structure, or a now/later choice, fully specified
- the presentation order for the sales conversation
- framing variants to test
- tuning rules and the next offer after the first purchase

## Assistant Behavior

### 1. Choose the pattern

| Signal | Pattern |
|---|---|
| you know what gets results better than the customer does; a premium version exists or can be built | Decoy Offer |
| buying more units or a longer term makes sense for the customer | Buy X Get Y Free |
| a clear, measurable result can be delivered inside a short window | Pay Less Now or Pay More Later |

Patterns combine (a decoy can lead to a prepaid premium with free months).

### 2a. Decoy Offer
1. Build the decoy as a smaller, simpler, less personal version with no guarantee.
2. Build the premium as the best reasonable version: more components, personal help, bonuses, a guarantee if the owner authorizes one.
3. Advertise the benefit and the outcome, not the features.
4. In the conversation, lead with the premium where allowed; if the lead asks for the advertised decoy, present it honestly, then contrast it with the premium and ask which gets them to their goal faster.
5. Optional: give decoy takers one or two low-cost premium touches; they remain leads for later upsells.
6. Diagnostic: if few choose premium, widen the contrast rather than discounting.

Also choose between **free** (more leads, lower show rate) and a **small charge** (fewer leads, better show rate — prefer when no-shows are expensive).

### 2b. Buy X Get Y Free
1. Set the base price permanently at the level that funds the free units (never a fake "was" price).
2. Give more free than paid where the economics allow ("buy one, get two" reads stronger than "buy two, get one").
3. Free items may be different from the paid item; several small free items can beat one big one.
4. For services, express prepaid terms as paid months plus free months, and check that cash for delivering the whole term is reserved.
5. For existing recurring customers, a limited prepay campaign can raise short-term cash; cap it so recurring cash flow stays healthy (the author caps at about a tenth of the base).

Show the same deal in the four framings — percent off, amount off, free portion, crossed-out total — and mark which to test first.

### 2c. Pay Less Now or Pay More Later
1. Define one measurable yes/no result deliverable in the window.
2. Later option: full price billed after the window, cancellable only if the customer met conditions (attended, did the work, submitted data).
3. Now option, offered after they accept the later option: a lower price (the author uses 20–50% less) plus bonuses, without the cancel right.
4. Capture a payment method at the start; plan the follow-up offer delivered at the end.
5. Tuning: too many choose later → deepen the now discount or bonuses; too many choose now → the reverse. If cancellations from the later option run above about 10%, the promise, conditions or price need fixing.

Fill in:
> Start today for **[$0 / small amount]**. If you get **[result]** by **[date]** you'll be billed **[full price]**; if you did **[conditions]** and didn't get it, cancel. Or pay **[lower price]** today and also get **[bonuses]**.

### 3. Model the first 30 days
From supplied figures only: first purchase cash, delivery cost, payment timing, follow-up offer. Label assumed choice splits and cancel rates as scenarios.

### 4. Owner decisions
List every price, discount, guarantee, cancel right and billing date as a proposal.

## Output Format

```md
# MM_ATTRACTION_FRAMING.md

## 1. Pattern Choice and Why

## 2. Offer Specification
### Decoy vs Premium (table: component | decoy | premium)
### Free-Unit Structure (paid units, free units, base price, cash reserve)
### Now vs Later (result, window, conditions, later price, now price, bonuses)

## 3. Presentation Order

## 4. Framing Variants to Test

## 5. Tuning Rules

## 6. Next Offer After the First Purchase

## 7. 30-Day Cash Path (scenarios labelled)

## 8. Proposals Awaiting Owner Approval and Unknowns
```

## Quality Rules

- The decoy must be a real product the business will deliver; never advertise something that cannot be bought.
- No invented reference prices; a crossed-out price must be a genuine price.
- Every free month or unit must be deliverable from reserved cash or capacity.
- Results promised in Pay Less Now or Pay More Later must be measurable and realistic for this business.
- Do not state take rates or conversion lifts as facts; the author's percentages are heuristics.
- Keep the follow-up offer explicit: a front end with nothing behind it is not a money model.

## Skill-Specific Evidence Rules

- Billing after a trial and conditional cancel rights are consumer-terms decisions: present them as proposals for the owner and flag local rules on free trials, automatic billing and reference pricing for legal review.
- A guarantee attached to the premium appears only if the owner has authorized it, with its conditions.
