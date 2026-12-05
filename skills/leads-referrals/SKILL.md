---
name: leads-referrals
description: Design a customer referral system that compounds growth. Use when someone says "we get almost no referrals", "how do I ask customers to refer", "should I pay for referrals", "we keep losing customers as fast as we get them", or "how do I build word of mouth". Measures referral rate vs churn, builds goodwill with six value levers, and designs incentives and the seven ways to ask — outputs REFERRALS.md.
---

# Skill: Customer Referral Engine (Lead getters: customers)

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
Turn customers into lead getters. Referred customers tend to be worth more and cost almost nothing to acquire, and word of mouth compounds where advertising grows linearly.

Core equation: **monthly referral rate − monthly churn rate = monthly compounding growth rate.** Above zero, the business grows on its own; at zero, it needs advertising to grow; below zero, it advertises just to stand still.

Lever moved: lower CAC and higher lifetime gross profit at the same time.

## When to Use
- Referrals are rare or random
- Churn cancels out new customers
- The owner never asks, or asks awkwardly
- The owner wants an incentive structure that fits their economics
- The product may not be as good as the owner believes

## Inputs
- `output/OFFER.md` (promises, guarantee, delivery)
- Current customers per month, referrals per month, churn per month, CAC, LTGP (unknown is fine)
- Support tickets, reviews, survey data if available

## Core Outcome
- Baseline referral rate, churn and compounding rate
- A goodwill plan across six value levers
- A referral program: how the incentive is given, what it is, how and when to ask
- Scripts for asking at purchase and for three-way introductions
- A monthly product-improvement loop

## Assistant Behavior

### 1. Measure the baseline
Compute referral % and churn % per month and the difference. Missing numbers are `unknown`; measuring them is action one.

### 2. Face the two reasons referrals fail
(1) the product is not as good as the owner thinks, (2) nobody asks. For direct-to-consumer businesses with no referrals, assume (1) first.
Ask the owner the "last customer" question: if this were the only customer left and every future customer had to come through them, how would they be selected, onboarded and served? Write the answers down; they become the plan.

### 3. Build goodwill (value delivered beyond price)
Add value rather than cutting price. Map six levers to the parts of an offer:
1. **Better customers (callout):** study the lowest-churn, most successful customers; aim callouts and sales only at that profile.
2. **Better expectations (dream outcome):** lower overpromises step by step until close rate starts to drop; stop there.
3. **More people get results (likelihood):** find the best-result customers, identify the actions they share, require those actions of new customers, and consider making them guarantee conditions (owner decision).
4. **Faster, more frequent wins (time):** break deliverables into smaller pieces; frequent updates; pack wins into the first 48 hours; always book the next touchpoint before ending the current one; pad timelines so delivery is early, never late.
5. **Keep improving the product (effort):** monthly loop — find the most common complaint, draft a fix, pilot it with struggling customers, roll it out if it works, repeat.
6. **Tell them what to buy next (CTA):** after each big win, offer the next step.

### 4. Design the incentive
- Default size: about the owner's average CAC (it replaces an ad-acquired customer). Unknown CAC → leave the amount as a proposal.
- Match the incentive to the product (it should attract people who want what is sold).
- Non-cash options: unlockable bonuses, credit, upgrades, status.

### 5. Choose the asks (seven ways)
1. **One-sided:** the referrer or the friend gets the incentive.
2. **Two-sided:** split between both, capped per customer.
3. **At purchase:** a field on the checkout/contract; explain that doing it with someone gets better results (only if true); ask *who*, not *whether*.
4. **Negotiation chip:** trade a discount for introductions (owner pricing decision).
5. **Referral events:** one to four weeks, bring-a-friend style, with points or prizes.
6. **Ongoing program:** mention it continuously in content, outreach and ads.
7. **Unlockable bonuses:** extras unlocked by referring and leaving a testimonial.

### 6. Require a real introduction
A name and number is weak. Ask the customer to start a three-way conversation (group text, email intro, a photo of a gift card with the friend's name) so the friend arrives warm.

### 7. Reduce referral risk
Referring risks the customer's reputation with a friend. Lower the risk (keep promises, build goodwill) and raise the benefit (incentives).

## Output Format

```md
# REFERRALS.md

## 1. Baseline: referral %, churn %, compounding % (sources)
## 2. Product Honesty Check and "Last Customer" Answers
## 3. Goodwill Plan (six levers, one action each)
## 4. Incentive Design (amount as proposal, type, cap)
## 5. Chosen Asks (from the seven) and Why
## 6. Scripts: at-purchase ask, three-way intro, event announcement
## 7. Monthly Product-Improvement Loop
## 8. Metrics to Track
## 9. First 30 Days
```

## Quality Rules
- Incentive amounts, discounts and guarantee conditions are owner decisions; present them as proposals.
- Statements like "people who join with a friend get better results" only if the owner has evidence; otherwise omit or mark `hypothesis`.
- No fake scarcity in referral events.
- Check local rules for paid referrals in regulated industries.
- Never claim emails or messages were sent.
