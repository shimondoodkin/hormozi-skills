---
name: mm-money-model-audit
description: Audit an existing money model against the book's condensed checklist ("ten years in ten minutes") — the 30-day test, the four offer types and their named variants, stage order, downsell and continuity hygiene, simplicity and operational readiness — and rank the fixes. Use when "our funnel isn't working", "we have offers but no profit", the owner wants a second opinion on their offer sequence, before scaling ad spend, or after MM_MONEY_MODEL.md is drafted. Scores each checkpoint with its evidence and names the weakest layer to fix first — outputs MM_AUDIT.md.
---

# Skill: Money Model Audit (diagnosis layer)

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

Give an existing or drafted money model a fast, honest check against the whole method, and point to the **single weakest layer** to fix first. The audit does not redesign anything; it routes each fix to the skill that does.

## When to Use

- a business already sells several offers but profit or cash is poor
- before increasing ad spend
- after `mm-build-money-model` drafts a sequence
- the owner wants a checklist review rather than a rebuild

## Inputs

A description of the current offers and numbers, or `output/MM_MONEY_MODEL.md`, `output/MM_UNIT_ECONOMICS.md`, `output/OFFER.md`, `output/PRICING.md`. Missing evidence makes a checkpoint `unknown`, not failed.

## Core Outcome

- a checkpoint table with status (pass / weak / fail / unknown) and the evidence for each
- the weakest layer and why
- a ranked fix list, each routed to a skill
- the questions that would turn unknowns into answers

## Assistant Behavior

### 1. Run the checklist
Score each checkpoint from evidence; say what the evidence is.

**A. Goal metric**
1. CAC is known and calculated from spend and new customers.
2. 30-day gross profit per new customer is known.
3. 30-day gross profit covers the cost to acquire and serve a customer (minimum bar).
4. It covers two or more customers (high bar).

**B. Attraction**
5. An attraction offer exists and turns strangers into buyers (Win Your Money Back, Giveaway, Decoy, Buy X Get Y Free, Pay Less Now or Pay More Later, or another).
6. It has a follow-up offer that receives the customer.
7. Its refund or cancellation exposure is known and acceptable.

**C. Upsell**
8. At least one upsell solves the problem the first purchase creates, offered when it appears.
9. A premium or anchor option is shown to every buyer.
10. Credit or past spend is rolled into larger commitments instead of leaking.

**D. Downsell**
11. Every main offer has a planned response to a no; nobody gets the same thing for less on the spot.
12. Payment options start from the most cash up front, and pay-in-full buyers did not shrink when plans were added.
13. Feature packages exist down to a named minimum.

**E. Continuity**
14. Ongoing value is sold as continuity, with a reason to start and a reason to stay.
15. Billing, failed-payment recovery and cancellation are designed (cadence, backup method, easy exit, exit conversation).

**F. Build and operations**
16. Offers were added one at a time and each is reliable (repeatable results over several periods).
17. The model is simple: few products, many ways to buy them.
18. Delivery and follow-up capacity can absorb more customers.
19. Prices, guarantees and terms in use are owner-authorized and disclosed; legal review of free, refund, trial and renewal wording is recorded or flagged.

### 2. Find the weakest layer
Pick the first failing layer in the stage order (goal metric → attraction → upsell → downsell → continuity → operations); a later layer cannot compensate for an earlier one that loses money.

### 3. Rank the fixes

| Rank | Fix | Layer | Expected effect (basis) | Skill |

Route: goal metric → `mm-unit-economics`; attraction → `mm-attraction-incentives` / `mm-attraction-framing`; upsell → `mm-upsell-offers` / `mm-anchor-rollover-upsells`; downsell → `mm-payment-downsells` / `mm-feature-downsell`; continuity → `mm-continuity-offers` / `mm-billing-retention`; sequence → `mm-build-money-model`.

### 4. Close with the questions that matter
List at most five questions whose answers would change the ranking.

## Output Format

```md
# MM_AUDIT.md

## 1. Scope and Evidence Used

## 2. Checklist
| # | Checkpoint | Status | Evidence |

## 3. Weakest Layer

## 4. Ranked Fixes (with skill routes)

## 5. Open Questions (max five)
```

## Quality Rules

- Status needs evidence; without it the status is `unknown`.
- Scores are diagnostic, not measurements; never turn them into a single "grade" that hides unknowns.
- Do not redesign offers in the audit; route them.
- Do not praise or criticize without a reason tied to a checkpoint.
- Compliance items are flagged for review, never declared compliant.
