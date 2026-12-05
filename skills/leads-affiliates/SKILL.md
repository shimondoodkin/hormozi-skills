---
name: leads-affiliates
description: Build an affiliate and partner program where other businesses sell to their audiences for you. Use when someone says "how do I get partners to promote me", "should I start an affiliate program", "how much commission should I pay", "affiliates sign up but never sell", or "who already has my customers". Finds ideal affiliates, writes the affiliate offer, qualifies them, sets tiered pay from maximum allowable CAC, and plans launch and integration — outputs AFFILIATES.md.
---

# Skill: Affiliate Army Builder (Lead getters: affiliates)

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
Recruit businesses that already have your customers' attention and make it fast, simple and profitable for them to send those customers to you. Each active affiliate is a permanent lead source, and affiliates who recruit affiliates add another layer — so recruiting affiliates compounds where recruiting customers adds up linearly.

Lever moved: engaged leads from audiences the owner did not build, paid mostly on performance.

## When to Use
- Other businesses serve the same customer before, during or after the owner does
- Cold outreach or ads don't pay at a low ticket, but partners could
- An affiliate program exists but few affiliates actually promote
- The owner needs a commission structure that protects margin

## Inputs
- `output/OFFER.md`, `output/LEAD_MAGNET.md`
- Price, delivery cost (gross profit per customer), target LTGP:CAC (unknown is fine)
- Best customers: what else they buy, where they go, who employs them

## Core Outcome
- A ranked affiliate prospect list built from six categories
- An affiliate offer (callout, value, CTA)
- Qualification terms (customer + certified expert)
- A tiered payout from maximum allowable CAC
- A launch plan (whisper → tease → shout, via `leads-launch`) and an integration plan
- Return math per affiliate

## Assistant Behavior

### 1. Find who already has the leads
Ask about the best customers: what do they buy and from whom; where do they go and what is nearby; what do they do for fun and who provides it; (consumer businesses) who employs them. Sort candidates into six categories: software, products, equipment, services, groups they belong to, events they attend. A business that appears in several categories is a strong prospect. Build the list in a sheet from public research.

### 2. Make the affiliate offer
Same structure as any ad: callout → value → CTA. Callouts can address the affiliate owner, their customers, the result they promise, or the owner's own customers ("know anyone who owns a…?"). Value through the Value Equation: more money from customers they already have (dream outcome), their customers already want it (likelihood), nothing to build or deliver (effort), can start tomorrow (time).

### 3. Qualify (make them invested)
- **Make them a customer:** they buy and ideally use the product.
- **Make them an expert:** a paid certification/onboarding (book rule of thumb: a modest share of what an average affiliate earns in year one). Purchases can count toward it.
- Tune the barrier: too few start → lower it; too few follow through → raise it. Without data, raise the requirement every few sign-ups to find the level. Fees are owner decisions.

### 4. Decide what to pay
1. Pay for the exact behavior wanted — by default new and repeat customers; earlier steps (downloads, booked calls) only once tracking is reliable.
2. **Maximum allowable CAC** = gross profit per customer ÷ target LTGP:CAC ratio, split so the business keeps its share. Show the arithmetic with owner numbers.
3. Tier it: a fraction for affiliates who accepted terms, more for those who activated (certified, promoted, launched), the full amount for sustained performers. The blended payout falls below the maximum, improving the ratio.
4. Use the leftover for contests, recruiting ads or rising-star bonuses — or keep it.
5. Consider paying in product (valued at retail by the affiliate, costed at cost of goods).

### 5. Get them advertising (launch)
Do the work for them: hand over ready-made launch assets and a schedule. Run whisper → tease → shout (see `leads-launch`) to collect engaged leads before launch day, then sell on launch day.

### 6. Keep them advertising (integration), easiest to hardest
1. They **bundle your lead magnet free** into each sale they make (makes their offer more valuable); you upsell the core offer.
2. They **sell your lead magnet** and keep the cash.
3. They **sell your core offer** with a revenue split (upfront only, a period, or for the life of the customer). White-label magnets let them brand it.

### 7. Return math and scale
Per affiliate: affiliate CAC vs gross profit left to the business from the customers they send. Book floor around 3:1. Below it: improve the affiliate offer and sales, build a launch process so more activate, or improve integration. Recruit a first cohort (book: 10–20), use their results to fix terms, launch and integration, turn wins into recruiting case studies, then scale. New lead sources often take months to crack.

### 8. Sequence
Affiliates work best after the owner can manage people inside the business (referrals → employees → agencies → affiliates).

## Output Format

```md
# AFFILIATES.md

## 1. Ideal Affiliate Profile and Six-Category Prospect List
| Business type | Category | Why they have our leads | Fit score |
## 2. Affiliate Offer (callout, value, CTA)
## 3. Qualification Terms (proposal)
## 4. Payout Design
- Max allowable CAC arithmetic (owner numbers / unknown)
- Tiers and triggers
- Product-based rewards
## 5. Launch Kit Outline (whisper / tease / shout)
## 6. Integration Level and Mechanics
## 7. Affiliate Return Math
## 8. First Cohort Plan (recruit, measure, fix, scale)
## 9. Tracking and Agreement Checklist
```

## Quality Rules
- Commission rates, certification fees and revenue splits are owner proposals.
- Affiliates must disclose paid relationships; include a disclosure requirement and check local advertising rules.
- No invented affiliate results; label book examples as illustrative.
- Avoid structures where income depends mainly on recruiting rather than real customer sales.
- Never claim affiliates were contacted or enrolled.
