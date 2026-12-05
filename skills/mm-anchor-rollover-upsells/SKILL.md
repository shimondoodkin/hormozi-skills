---
name: mm-anchor-rollover-upsells
description: Design Anchor Upsells (show a genuine premium at several times the core price first, then the core option as the rescue) and Rollover Upsells (credit past spend toward a bigger next commitment, including win-backs, refund rescues, competitor switches and gift-card referrals). Use when buyers with big budgets get small offers, there is no premium tier, challenge or trial credit leaks away, past customers have lapsed, a refund request arrives, or the owner asks "how do I get customers onto a longer plan". Sets anchor price, credit size, urgency and scripts — outputs MM_ANCHOR_ROLLOVER.md.
---

# Skill: Anchor and Rollover Upsells (upsell layer)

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

Two ways to raise how much each customer commits:

- **Anchor Upsell** — present a real premium version first, priced at several times the core offer. Most decline; the core offer then feels modest, buyers spend more than they planned, and a few take the premium.
- **Rollover Upsell** — credit what a customer already spent toward a bigger, longer next offer, as a one-time decision. It converts credit from an attraction offer, lapsed customers, unhappy customers and competitors' customers into longer commitments.

Lever moved: higher 30-day cash per customer and longer tenure.

## When to Use

- the business has no premium option, or presents its cheapest option first
- customers with large budgets buy small
- Win Your Money Back credit or trial value is used up and customers then leave
- a list of lapsed customers exists
- a refund request or complaint comes in
- competitors leave unhappy customers in long contracts

## Inputs

`output/OFFER.md`, `output/PRICING.md`, `output/MM_ATTRACTION_INCENTIVES.md`, `output/MM_UPSELLS.md`, or a description. Facts: core price and delivery cost, what a premium could include, the next bigger offer, available credit amounts, list of lapsed customers (count only), refund policy. Each a value or `unknown`.

## Core Outcome

- an anchor (premium) offer the owner would gladly deliver, its price proposal and the rescue script
- a rollover design: who, what, how much credit, how applied, urgency
- optional gift-card referral play
- the 30-day and term effect, with scenarios labelled

## Assistant Behavior

### 1. Anchor Upsell
1. Define the premium: same primary benefit as the core, plus secondary features that matter to status or convenience (personal access, faster service, better materials, longer protection). It must be something the business genuinely wants to sell.
2. Price proposal: the author's range is about 5–10× the core price; label it as a heuristic.
3. Conversation order: present the premium sincerely → wait for the reaction → ask whether the premium element matters to them → present the core option, ready in hand → ask how they want to pay.
4. If there is no reaction to the premium price, they may simply buy it: ask how they want to pay.
5. Keep the premium on the menu even if few buy; under-offering someone with a large budget costs more than over-offering someone with a small one.

### 2. Rollover Upsell
1. **Who**: lapsed customers (for example six or more months since last purchase), current customers ready for more, unhappy customers before a refund, competitors' unhappy customers, or attraction-offer winners.
2. **What**: a more expensive next offer — more, better or different.
3. **How much**: credit should be a minority of the next price; the author keeps the effective discount at about a quarter or less (next offer at least about 4× the credit). Bigger credit → more takers, less profit per sale.
4. **How applied**: in full up front, or spread across the term (for example a monthly reduction over 12 months so the customer pays from day one).
5. **Urgency**: one-time, decided in the conversation; after that it is full price.
6. Offer the rollover before processing a refund ("start over with credit"), but always honour a refund the customer still wants.

Fill in:
> You've already put **[credit]** into **[past purchase]**. If you move to **[next offer]** today, we'll apply all of it, which brings it to **[effective price]** — this only applies now.

### 3. Optional gift-card referral play
Sell or give gift cards worth a meaningful share of a larger offer, usable only by someone else; ask who it is for and request an introduction; apply the card toward an offer roughly five times its value. Treat this as an attraction channel and flag gift-card rules for legal review.

### 4. Model the effect
From supplied figures: anchor take rate (scenario), rollover take rate (scenario), cash in the first 30 days and over the term, compared with CAC.

## Output Format

```md
# MM_ANCHOR_ROLLOVER.md

## 1. Anchor Offer
- Premium contents (same primary benefit + secondary features)
- Price proposal and basis
- Conversation order

## 2. Rollover Design
| Audience | Credit | Next offer | Applied how | Urgency |

## 3. Scripts (structure, in the owner's voice)

## 4. Gift-Card Referral Play (optional)

## 5. Effect on 30-Day Cash and Term (scenarios labelled)

## 6. Proposals, Unknowns and Holds
```

## Quality Rules

- The anchor is real and deliverable; a fake premium destroys trust and the effect.
- Never invent a past price or credit the customer did not earn.
- A rollover is an offer, not a refund barrier: refunds stay available on request.
- Contact only customers the business may lawfully contact; list counts, not personal data.
- Prices, credits and deadlines are proposals until the owner approves.
- Do not claim the author's case results will repeat; label them as illustrations.
