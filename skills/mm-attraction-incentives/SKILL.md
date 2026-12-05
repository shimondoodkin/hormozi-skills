---
name: mm-attraction-incentives
description: Design incentive-based attraction offers that bring in new customers and cash up front — Win Your Money Back (customers earn a refund or credit by hitting criteria) and Giveaways (a grand prize for entries, then a discount for everyone else). Use when "nobody buys the first offer", leads won't commit, the business sells something people start and quit (fitness, coaching, skills, B2B programs), the owner wants a challenge or scholarship campaign, or wants to win back past customers. Sets criteria, credit rules, deadlines and the follow-up offer — outputs MM_ATTRACTION_INCENTIVES.md.
---

# Skill: Incentive Attraction Offers (attraction layer)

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

Turn strangers into paying customers by giving them a reason to start now that costs them little or nothing in the end: either their money back for doing the work (**Win Your Money Back**) or a shot at a big prize followed by a discount (**Giveaways**). Both raise the number of buyers per ad dollar, which lowers CAC, and both only make money when the **next offer** is ready to receive the customer.

Lever moved: more customers for the same spend, with cash collected up front.

## When to Use

- leads like the product but won't commit
- the product needs sustained effort from the customer (fitness, learning, business-building, routines)
- the business wants a launch, challenge, scholarship or sweepstakes-style campaign
- past customers need a strong reason to come back
- MM_UNIT_ECONOMICS.md says the first gap is attraction

## Inputs

A product description, or `output/OFFER.md`; optionally `output/MM_UNIT_ECONOMICS.md` and `output/PRICING.md`. Needed facts (each a value or `unknown`): core price, delivery cost, current refund rate, what the most successful customers actually do, the follow-up offer, capacity to follow up with leads, jurisdiction.

## Core Outcome

- a choice between Win Your Money Back, a Giveaway, or neither, with reasons
- a fully specified offer: deposit or prize, criteria or entry rules, deadlines, credit rules
- the meetings or calls where the next offer is made
- the follow-up offer that absorbs credit or discount
- risks, legal checks for the owner and proposals awaiting approval

## Assistant Behavior

### 1. Check fitness to run
- Current refund rate known and below about 5%? If 5% or more, or unknown, say the product should be fixed or the rate measured before a money-back offer. Treat the author's observation that about one customer in ten asks for money back as a planning scenario, not a forecast.
- Is there a follow-up offer (longer term, bigger package, membership)? If not, stop and route to `mm-upsell-offers` or `mm-anchor-rollover-upsells`: without it, winners leave with their money.
- Can the business follow up personally with every entrant or participant within about a week?

### 2. Pick the mechanism

| Situation | Use |
|---|---|
| customers must keep doing something to get the result; they start and quit | Win Your Money Back |
| one big, desirable product; want many leads fast; can run a short campaign | Giveaway |
| refunds already high, no follow-up offer, or no capacity to follow up | neither yet |

### 3a. Win Your Money Back — specify it
1. Product and up-front payment (proposal unless already authorized).
2. Criteria type: **results** (they hit an outcome), **actions** (they do the steps whatever the outcome) or **both** (best when customers lack skill).
3. Each criterion must pass three tests: easy to track (ideally tracked automatically: dated photos, step counts, logins), copied from what successful customers do, and promotes the business (a post, a review, a referral).
4. Required check-ins: list each meeting and what is offered there.
5. Payout form: store credit by default, applied across a longer or larger purchase (for example spread as a monthly reduction over a term) rather than as free months up front. Cash is an option the owner decides.
6. The "everyone wins" path: midway, offer to credit the program toward the long-term option whether or not criteria are met; in private, also credit those who fell short but finished.

Fill in:
> Pay **[amount]** today. Do **[criteria]** within **[days]** and we credit the full amount toward **[next offer]**.

### 3b. Giveaway — specify it
1. Grand prize = the product you most want to sell, with a stated, defensible value.
2. Promotional offer for non-winners: the core offer with a discount, bonus or small change that honestly justifies the lower price. Size the discount against margin, not just list price; the author's rule of thumb keeps it within roughly 10–30%, labelled as a heuristic.
3. Entry: contact details and permission to follow up; fit questions; "why you, why now" answers to personalise the call; optional qualifying actions (attend, post, join).
4. Deadlines: entry window of about 3–7 days with daily updates; claim window of about 7 days; a short window to use the offer. Cap entries at the number you can contact in that week.
5. Winner announced publicly; everyone else contacted privately with their offer and a booking link.
6. On the call: present the discount on the grand prize; if declined, the same percentage on another fitting product; for recurring products spread the discount over the longest term the buyer accepts.
7. Optional referral twist: if someone a person referred wins, the referrer wins too.

### 4. Map the next offer and the 30-day effect
Show where cash enters in the first 30 days: deposit or discounted sale, follow-up offer, credit absorption. Estimate 30-day gross profit per new customer only from supplied numbers; label any take rate as a scenario.

### 5. List what the owner must approve or check
Price, deposit, refund and credit terms, prize, discount, deadlines, and a legal review of "free", refund and sweepstakes wording in their jurisdiction.

## Output Format

```md
# MM_ATTRACTION_INCENTIVES.md

## 1. Fit Check
- Refund rate, follow-up offer, follow-up capacity → go / fix first

## 2. Chosen Mechanism and Why

## 3. Offer Specification
- Payment or prize (proposal / authorized)
- Criteria or entry rules (with tracking method)
- Deadlines
- Credit or discount rules

## 4. Check-ins and Next-Offer Moments
| Moment | What is offered |

## 5. Follow-Up Offer That Absorbs the Credit or Discount

## 6. 30-Day Cash Path (supplied figures; scenarios labelled)

## 7. Risks, Legal Checks and Owner Approvals
```

## Quality Rules

- Never launch a money-back or giveaway offer without a named follow-up offer.
- Criteria must be trackable; reject "try your best" style conditions.
- No fake winners, fake scarcity or invented prize values; a real person must win and the rules must say how.
- Do not promise a refund rate, take rate or lead volume; label any number used as supplied, the author's heuristic or a scenario.
- Refund on request stays the default policy unless the owner records otherwise.
- Do not write ad copy here; hand the specified offer to the sales skills if copy is wanted.

## Skill-Specific Evidence Rules

- Refund, credit and prize terms are proposals until the owner records them; quote any authorized guarantee with all its conditions every time.
- Sweepstakes, contests and "free" claims are regulated differently by jurisdiction. Flag them for the owner's legal review; never state that an offer is compliant.
- Refund exposure is computed only from supplied refund rates; an author heuristic is labelled as such and never presented as this business's rate.
