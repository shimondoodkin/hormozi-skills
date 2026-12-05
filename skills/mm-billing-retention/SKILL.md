---
name: mm-billing-retention
description: Tighten how recurring revenue is billed and kept — four-week billing cycles, a small processing fee waived for a backup payment method, payday-aligned charges and same-day retries, a lifetime rate that begins just after the usual cancellation month, cancellation fees that equal the discount received, easy-to-find cancellation and an exit conversation that can save the customer. Use when subscriptions leak, cards fail, churn spikes at a predictable month, cancellations turn into bad reviews, or the owner asks "how do I reduce churn" or "how should I bill members". Outputs MM_BILLING_RETENTION.md.
---

# Skill: Billing and Retention (continuity layer)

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

Most recurring businesses lose money in the plumbing: billing on calendar months, letting cards fail, and letting customers leave at the same predictable point. This skill applies the book's billing and cancellation tactics to raise cash per customer and keep customers longer, without trapping anyone.

Lever moved: more cash per recurring customer and longer tenure.

## When to Use

- a membership or subscription exists or is being designed (`mm-continuity-offers`)
- failed or expired cards cause involuntary churn
- churn clusters around a particular month
- cancellations end in complaints or public reviews
- the owner wants more margin from the same recurring base

## Inputs

`output/MM_CONTINUITY.md`, `output/PRICING.md`, or a description. Facts: price, billing cadence, margin, payment methods and fees, churn by month if known, current cancellation policy and process. Each a value or `unknown`.

## Core Outcome

- billing cadence and payment-method proposals with their arithmetic
- a lifetime-rate or loyalty design placed at the churn point
- a cancellation policy and an exit-conversation process
- a measurement plan
- proposals and legal checks for the owner

## Assistant Behavior

### 1. Cadence
Compare billing every four weeks with monthly: a year has thirteen four-week cycles and twelve months, so the same price yields about 8% more revenue a year. Show the effect on yearly gross profit from supplied margin, e.g.:

> At **[price]** and **[margin]%**, thirteen cycles instead of twelve adds **[amount]** revenue and **[amount]** gross profit per customer-year.

Disclose the cadence clearly; it is a material term.

### 2. Payment method and fees
- A small processing fee (the author uses about 3%) can be waived when the customer adds a backup payment method, which reduces involuntary churn from failed cards. Prefer low-cost methods such as bank debit where available.
- Charge on the customer's pay dates where known; retry a failed charge several times the same day before marking it failed.
- Compute the effect from supplied margin; the author's margin examples are illustrations.

### 3. Loyalty placed at the churn point
If the month most customers leave is known, offer a lower lifetime rate that begins just after that month, and remind customers as it approaches. If churn by month is unknown, propose measuring it first.

### 4. Cancellation design
- Decide the policy before launch: notice period, a fee, or cancel any time. Lighter terms bring more sign-ups and more cancellations; stricter terms bring fewer of both.
- Where a fee exists, the author's preference is that it equals the discount the customer actually received, returning them to the month-to-month price.
- Make the way to cancel easy to find; hidden exits produce public complaints and lost saves.

### 5. Exit conversation
1. Invite every cancelling customer to a short conversation, offering to waive any cancellation fee in return.
2. Let them explain fully; agree with what went wrong.
3. Fix what can be fixed.
4. If they wanted more than their tier gives, offer a rollover to a higher tier (`mm-anchor-rollover-upsells`); if they use less, offer a cheaper plan (`mm-feature-downsell`).
5. Process the cancellation promptly if they still want to leave.

The author reports saving a sizeable share of those who agree to the conversation; treat that as an illustration and measure your own save rate.

### 6. Measurement plan
Track: involuntary churn, churn by month of tenure, save rate in exit conversations, share of customers with a backup method, revenue per customer-year.

## Output Format

```md
# MM_BILLING_RETENTION.md

## 1. Current Billing and Churn Facts (supplied / unknown)

## 2. Cadence Proposal and Arithmetic

## 3. Payment Methods, Fees and Collection

## 4. Loyalty at the Churn Point

## 5. Cancellation Policy

## 6. Exit Conversation Process

## 7. Measurement Plan

## 8. Proposals, Unknowns and Legal Checks
```

## Quality Rules

- Every change is disclosed to customers before it applies; never change an existing customer's terms silently.
- Cancellation is never made hard to find or slow to process.
- Show all arithmetic; margins and churn are supplied or `unknown`.
- Fees, cadences, loyalty rates and cancellation terms are proposals until the owner approves.

## Skill-Specific Evidence Rules

- Surcharges, card fees, automatic renewal and cancellation rules differ by jurisdiction and payment network; flag them for legal and processor review and never state compliance.
- Existing contracts keep their terms; changes apply to new or consenting customers only.
