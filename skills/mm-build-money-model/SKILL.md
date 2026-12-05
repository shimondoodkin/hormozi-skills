---
name: mm-build-money-model
description: Assemble a complete money model — the ordered sequence of attraction, upsell, downsell and continuity offers — in stages (get cash, get more cash, get the most cash), with a 30-day gross profit vs CAC feasibility check and a one-offer-at-a-time rollout plan. Use when the owner asks "build my money model", "what should I sell after the first sale", "put my offers in order", "how do I make customers pay for their own acquisition", or after individual offer skills have run. Consumes OFFER.md, PRICING.md and the MM_ files when present — outputs MM_MONEY_MODEL.md.
---

# Skill: Build the Money Model (assembly layer)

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

Put the offers in the order that makes the most cash the fastest, and prove on paper — with honest unknowns — whether a new customer's first 30 days pay for their acquisition. A money model is built in stages, one offer at a time, each made reliable before the next is added; launching everything at once usually breaks delivery.

Stages:
1. **Get cash** — an attraction offer that at least covers acquisition cost.
2. **Get more cash** — upsells after a yes, downsells after a no, pushing 30-day gross profit well above CAC.
3. **Get the most cash** — continuity plus a bulk-prepay option, for lifetime value and one last sale inside the window.

Goal: at minimum, 30-day gross profit per new customer exceeds the cost to acquire and serve them; the stronger goal is enough to acquire and serve two or more new customers.

## When to Use

- the owner wants the whole sequence, not one offer
- several offer designs exist and need ordering
- deciding what to build next
- checking whether the model can fund advertising before spending more

## Inputs

Any of: `output/OFFER.md`, `output/PRICING.md`, `output/MM_UNIT_ECONOMICS.md`, `output/MM_ATTRACTION_INCENTIVES.md`, `output/MM_ATTRACTION_FRAMING.md`, `output/MM_UPSELLS.md`, `output/MM_ANCHOR_ROLLOVER.md`, `output/MM_PAYMENT_DOWNSELLS.md`, `output/MM_FEATURE_DOWNSELL.md`, `output/MM_CONTINUITY.md`, `output/MM_BILLING_RETENTION.md`; or a description. Missing layers are `not_requested` or `not_applicable`, never assumed.

## Core Outcome

- the offer sequence by stage, with the moment and trigger of each offer
- the 30-day cash waterfall per 100 new customers, with every figure's source
- the feasibility verdict against CAC (or `unknown` with the missing inputs)
- the rollout order: which offer to perfect first, the reliability test before adding the next
- operational and capacity risks
- the owner decisions list

## Assistant Behavior

### 1. Inventory and fill gaps
List what exists for each type. For empty slots, propose one candidate pattern and name the skill that designs it; do not invent full designs here.

| Stage | Type | Offer | Pattern | Status (existing / designed / proposed / gap) |

### 2. Sequence
Place each offer at its moment:
- attraction → first purchase
- the first upsell at the moment the attraction offer exposes the next problem
- a downsell behind every offer that gets a no (payment first if they want to pay less now, feature if they want to pay less overall)
- continuity offered inside the first 30 days if it fits; if the natural moment is later, offer it then
- the bulk-prepay option right after joining continuity, renewing into regular continuity

Keep it simple: many ways to sell a few products beat many products. Affiliate products can fill a gap without delivery work.

### 3. 30-day cash waterfall (per 100 new customers)

| Offer | Buyers (label) | Price | Gross profit each | 30-day gross profit |

Then:
> 30-day gross profit per new customer = total ÷ 100 = **[x]**; CAC = **[y]**; ratio **[x ÷ y]**.

Take rates come only from supplied data; otherwise run labelled scenarios (for example low / expected / high) and never call a scenario a forecast. Apply `<plugin_root>/references/commercial-feasibility.md`: contribution is before omitted costs; list them.

### 4. Verdict
- ratio unknown → name the inputs to collect first
- below 1 → which stage is weakest and the next offer to build
- 1 to 2 → self-funding; strengthen stage 2 before scaling spend
- 2 or more → acquisition can scale until capacity or lead supply binds

### 5. Rollout plan
Growth order: reliable customers → customers who pay for themselves → customers who pay for others → maximum lifetime value → maximum ad spend. For each step: the offer to launch, the reliability test (for example several consecutive periods at target), and what is deferred. New offers may start at a lower proposed price and step up while the extra cash outweighs lost sales.

### 6. Operations and capacity
Name what breaks as volume grows (delivery capacity, follow-up calls, billing, support) and whether an operator or hire is needed before spend increases.

### 7. Owner decisions
Every price, guarantee, refund term, fee, credit and contract term in the model, each marked authorized (with reference) or proposal.

## Output Format

```md
# MM_MONEY_MODEL.md

## 1. Goal Metric and Current Baseline

## 2. Offer Sequence by Stage
### Stage 1 — Get Cash
### Stage 2 — Get More Cash
### Stage 3 — Get the Most Cash

## 3. 30-Day Cash Waterfall (per 100 new customers; sources and scenarios labelled)

## 4. Feasibility Verdict vs CAC (inputs used, omitted costs)

## 5. Rollout Order and Reliability Tests

## 6. Operations and Capacity Risks

## 7. Owner Decisions (authorized / proposal)

## 8. Unknowns and What Would Change the Verdict
```

## Quality Rules

- Never launch every offer at once; the rollout is one offer at a time.
- A ratio without its inputs is not a verdict.
- Gross profit is not net profit; overhead, tax and refunds stay listed as omitted unless supplied.
- Scenarios are labelled every time they appear and never summed with measured figures without saying so.
- No offer enters the sequence without a moment and a trigger.
- Do not rewrite upstream designs; reference them and propose changes for the owner.

## Skill-Specific Evidence Rules

- Feasibility follows `<plugin_root>/references/commercial-feasibility.md`: money as amount, currency and cadence; unknown costs listed, not zeroed; final feasibility runs after the last change to scope, price or guarantee.
- Price and guarantee changes in the model remain proposals pending owner approval, even when the arithmetic favours them.
