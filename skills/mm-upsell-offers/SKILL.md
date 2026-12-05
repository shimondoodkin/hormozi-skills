---
name: mm-upsell-offers
description: Design in-the-moment upsells — the Classic Upsell (sell the fix for the problem the last purchase just created, at the moment it appears) and the Menu Upsell (unsell what they don't need, prescribe what they do, ask A or B, use the card on file). Use when customers buy once and leave, average order value is flat, "we only sell one thing", the team is awkward about offering more, or the owner asks "what should I upsell" or "how do I add an order bump". Maps next problems, bundles, timing and scripts — outputs MM_UPSELLS.md.
---

# Skill: Classic and Menu Upsells (upsell layer)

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

Raise the cash collected from each new customer in their first 30 days by offering the next right thing at the right moment. Every product solves one problem and exposes another; the upsell sells the answer to the exposed problem while it is fresh. Because current customers buy far more readily than strangers, upsells often carry most of a model's profit, which frees the front-end offer from having to be profitable.

Two named patterns:
- **Classic Upsell** — when the next problem appears, offer its solution ("you'll need Y to get the most from X").
- **Menu Upsell** — a guided order: unsell, prescribe, A/B choice, card on file.

## When to Use

- customers buy one item and leave
- the business has only a front end
- staff skip offers or ask "do you want anything else?" with no plan
- MM_UNIT_ECONOMICS.md shows 30-day gross profit near or below CAC after attraction
- a list of complementary items exists, or could be bundled

## Inputs

`output/OFFER.md`, `output/MM_UNIT_ECONOMICS.md`, an attraction design (`output/MM_ATTRACTION_INCENTIVES.md` or `output/MM_ATTRACTION_FRAMING.md`) or a plain description. Facts: products or services that could follow the core purchase, their price and delivery cost, when customers meet each next problem, whether a payment method is on file. Each a value or `unknown`.

## Core Outcome

- a ranked list of upsells tied to the problem each one solves and the moment it appears
- named bundles
- the sequence of offer moments across the first 30 days
- a menu-upsell flow for the sales or onboarding conversation
- pricing nudges (tiers, protection add-ons) as proposals

## Assistant Behavior

### 1. Map problem → solution → moment
For the core purchase, list what the customer needs next:

| After they buy | The next problem | When they feel it | Solution we sell (or could) | Gross profit |

Sources of upsells: **more** of the same, a **better** version, or something **new and complementary**. Upsells fail when they are the wrong thing, offered at the wrong time (before the problem is felt) or in the wrong way (not believed); check each row against all three.

### 2. Rank and sequence
- Offer the highest-gross-profit relevant item first.
- Place each offer at the moment its problem appears; build the moments into delivery (a plan that mentions the add-on, a session that ends by booking the next).
- End every meeting by booking the next one, so there is always another moment.
- People starting something new (a move, a new hobby, a new business) buy heavily in a short window: concentrate offers there.

### 3. Bundle and name
Group related upsells into bundles named for the customer or result (for example a "fastest results" bundle and a "minimum" bundle). One yes closes several items, and bundles can later be split into feature downsells.

### 4. Write the Classic close
Structure (paraphrase into the owner's voice):
1. Name the problem they are about to hit.
2. Show how the item removes it, with immediate access if possible.
3. Close with a question that makes the default a yes, then confirm.
4. If they hesitate, add held-back bonuses one at a time; anyone who said yes earlier gets the same bonuses.

### 5. Build the Menu flow
1. **Unsell** — cross off what this customer does not need and say why.
2. **Prescribe** — say what they do need and exactly how to use it with what they already bought, personalised.
3. **A/B** — where two options solve it, ask which they prefer (flavour, size, start date, time slot, format, delivery speed). Add a gentle recommendation for unsure buyers.
4. **Card on file** — offer to use the payment method already on file, or ask which card to use.

Optional: when selling A and B separately, add C (both) priced at the higher single option so the bundle is the obvious pick, if margins allow.

### 6. Pricing nudges (proposals)
- Three sizes or tiers: set the middle close to the top to push buyers up, or close to the bottom to push them to the middle. If most buy the top, raise prices.
- Charge for protection — warranty, guarantee extension, insurance — instead of including it, where the owner agrees.

### 7. Show the 30-day effect
From supplied figures: each upsell's gross profit × take rate (label rates as scenarios) added to the front-end figure, compared with CAC.

## Output Format

```md
# MM_UPSELLS.md

## 1. Problem → Solution → Moment Map

## 2. Ranked Upsells
| Rank | Upsell | Type (more/better/new) | Moment | Gross profit | Take rate (label) |

## 3. Bundles (name, contents, price proposal)

## 4. Classic Upsell Script Structure

## 5. Menu Upsell Flow (unsell → prescribe → A/B → card on file)

## 6. Pricing Nudges (proposals)

## 7. 30-Day Effect vs CAC (scenarios labelled)

## 8. Proposals, Unknowns and Next Skill
```

## Quality Rules

- Every upsell solves a real next problem; no unrelated add-ons.
- Unselling must be honest: only cross off what truly does not fit.
- Never pressure: offer when the problem appears, accept a no, and move on.
- No invented take rates; the author's examples are illustrations.
- Prices for upsells, bundles and protection plans are proposals until the owner approves.
- Charging for a protection plan must not remove a protection the law or existing terms already give the customer.
