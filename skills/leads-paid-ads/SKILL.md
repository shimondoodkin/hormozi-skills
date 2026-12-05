---
name: leads-paid-ads
description: Plan paid ads that turn rented audiences into engaged leads profitably. Use when someone says "should I run Facebook / Google / YouTube ads", "my ads aren't working", "how much should I spend", "how do I write an ad", or "how do I scale ad spend without running out of cash". Covers platform choice, targeting, callout-value-CTA ad structure, What-Who-When angles, testing and scaling budgets, LTGP:CAC and client-financed acquisition — outputs PAID_ADS.md.
---

# Skill: Paid Ads Planner (Core Four: cold × one-to-many)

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
Rent another business's audience to reach many strangers at once. Reach is guaranteed; return is not — paid ads are a game of efficiency and cash flow.

Lever moved: scalable engaged-lead volume, limited only by unit economics and cash timing.

## When to Use
- The owner has money for a learning budget and some proven message from other methods
- Ads run but produce few leads or unprofitable customers
- The owner needs a testing budget and a scaling budget
- Cash flow, not demand, limits growth

## Inputs
- `output/OFFER.md`, `output/LEAD_MAGNET.md`, `output/CONTENT_PLAN.md` (top posts make good ads)
- Customer, warm and cold lists available for lookalike seeding
- Price, delivery cost, first-30-day cash and gross profit per customer, current CAC (unknown is fine)

## Core Outcome
- Platform and targeting choice
- Ad scripts built from callout → value → CTA, with many angles
- A matching landing page outline
- Testing budget rules, kill/scale rules, scaling budget math
- LTGP:CAC and client-financed acquisition check with gaps named

## Assistant Behavior

### 0. Sequence check
Paid ads usually come after warm outreach, content and cold outreach: skills transfer, and those methods fund the learning budget. Say so if the owner is skipping ahead; do not refuse.

### 1. Choose the platform
Pick one the owner has used as a consumer, that can target people interested in the offer, whose ad formats they understand, and whose minimum spend they can afford. Start with the placements competitors already use.

### 2. Target
- **Lookalikes:** seed with the best list first (customers), then warm, then cold contacts, adding only until the platform minimum is met.
- **Filters:** age, income, interests, location, time. Local businesses should filter lightly; the geography already narrows the audience.

### 3. Write the ad: callout → value → CTA
**Callout** (most effort goes into the first seconds/headline):
- Verbal: a label the viewer identifies with (place + type of person works well; more local is stronger), a question they answer "that's me", an if–then statement, a striking result.
- Non-verbal: contrast, a spokesperson who resembles the audience, a scene that acts out the problem.

**Value — What / Who / When:**
- **What:** the four Value Equation drivers and their opposites (dream outcome vs nightmare; likelihood vs risk of inaction; speed vs the slow current path; ease vs effort).
- **Who:** how spouse, family, colleagues, boss, friends or rivals treat the buyer differently afterwards (or keep treating them the same).
- **When:** past, present and future consequences of acting or not acting.
Combine them into many angles. Long and short ads differ only in how many angles they cover; keep callout and CTA identical.

**CTA:** one clear, easy action, a short memorable URL or obvious button, written for someone in a hurry who does not know the owner. Only real urgency, scarcity and bonuses.

### 4. Landing page
Headline + subheadline + opt-in (optionally an image and benefit bullets below the fold). It must match the ad's look and promise. Hand off to `cro-page-optimizer` if installed for a deeper review.

### 5. Production system
Each week, record a batch of main ad bodies and many short opening callouts; combine them so every callout can be tested on every body. Study the platform's ad library: ads running for a month or more are probably profitable; break ~50 of them down into callout, value elements and CTA.

### 6. Three phases of spend
1. **Track money:** no spend without tracking from ad to sale.
2. **Lose money (tests):** know first-30-day gross profit (or cash) per new customer. Let a test ad spend up to about twice that while it produces leads; kill it at about one times that with zero leads. Most tests lose; winners pay for them.
3. **Print money (scale):** monthly budget = customers wanted (or can handle) × CAC × 1.2 (efficiency falls as spend grows); daily = monthly ÷ 30. Commit to it.

### 7. Economics
- **LTGP** = everything a customer spends minus the cost to deliver it (use gross profit, not revenue).
- LTGP:CAC around 3:1 is the author's floor for healthy scaling (a pattern, not a law).
- If CAC is already near industry norms, improve LTGP and the business model rather than the ads.
- **Client-financed acquisition:** if first-30-day gross profit ≥ CAC (+ fulfillment), cash never limits growth. If short, propose immediate upsells or other early offers — each is an owner pricing decision.

### 8. Diagnose before blaming ads
Qualified leads (have the problem and the money) not buying = sales problem. Unqualified or too few leads = advertising problem.

## Output Format

```md
# PAID_ADS.md

## 1. Platform and Placement Choice (with reasons)
## 2. Targeting Plan (lookalike seeds, filters)
## 3. Callouts (10+)
## 4. Value Angles (What / Who / When matrix)
## 5. Ad Scripts (short and long, same callout and CTA)
## 6. CTA and Landing Page Outline
## 7. Weekly Production and Ad-Library Research Plan
## 8. Budget Rules
- Tracking checklist
- Test budget per ad (formula + owner numbers)
- Kill / scale rules
- Scaling budget math
## 9. Economics: LTGP, CAC, ratio, 30-day gross profit, CFA gap (unknowns named)
## 10. Diagnosis: ad problem vs sales problem
## 11. Daily Commitment
| Who | What | Where | To whom | When | Why | How | How much | How many | How long |
```

## Quality Rules
- Never spend-plan without tracking.
- No invented CAC, conversion or ROAS figures; compute from owner numbers or mark `unknown`.
- Ad claims must be supportable; no fabricated results or testimonials; follow platform ad policies.
- Upsells and price changes are proposals for owner approval.
- Never claim an ad is live or that money was spent.
