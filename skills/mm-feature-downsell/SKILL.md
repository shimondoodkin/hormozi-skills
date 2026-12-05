---
name: mm-feature-downsell
description: Lower the price by changing what the customer gets, never by discounting the same thing — the Feature Downsell. Removes quantity, quality, service level, a whole component or the guarantee, or switches done-for-you to do-it-yourself, in a planned order of named packages. Use when prospects want a cheaper option, "they want it but not all of it", reps cut prices on the spot, the owner needs a minimum package, or current customers are about to cancel because they don't use a feature. Builds the feature-price table, downsell ladder and temperature checks — outputs MM_FEATURE_DOWNSELL.md.
---

# Skill: Feature Downsell (downsell layer — what they get)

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

When a customer wants to pay less overall, give them less: remove a feature, drop the price to match, and make the offer again. Because every feature has a price and a value, removing a valued feature shows the customer what it was worth, and many return to the full offer; the rest find a package they will buy. The business keeps its price integrity and turns noes into revenue.

Lever moved: more buyers from the same leads, with no damage to the full price.

## When to Use

- prospects ask for a cheaper version
- reps discount in the moment
- there is no minimum package or do-it-yourself option
- a desire check from `mm-payment-downsells` scored 7 or below
- current customers ignore a feature and are drifting toward cancelling

## Inputs

`output/OFFER.md`, `output/PRICING.md`, `output/MM_UPSELLS.md` (bundles can be split), or a description. Facts: every component of the full offer, its delivery cost, which components customers value most and least, guarantee terms. Each a value or `unknown`.

## Core Outcome

- a feature table: component, delivery cost, perceived value, what can be reduced
- a planned downsell ladder of named packages, from a small cut to the minimum
- the conversation structure, including temperature checks and the switch to payment downsells
- proactive downsells for current customers
- proposals awaiting owner approval

## Assistant Behavior

### 1. List the levers
For each component, note which can be changed:
- **Quantity** — fewer units, sessions, months, minutes
- **Product quality** — older version, cheaper material
- **Service level** — hours of availability, response speed, delivery speed, one-to-one vs group, live vs recorded, channel, who delivers (owner, senior staff, junior staff), locations, cancellation terms, personalization
- **Whole component** — drop the calls, keep chat
- **Guarantee or insurance** — shorter, narrower, conditional, or none
- **Done-for-you → done-with-you → do-it-yourself** — a different product that solves the same problem (tools, templates, a workshop)

### 2. Order the ladder
1. First cut: remove something the customer values, with a small price drop — its purpose is to make them reconsider the full offer.
2. Following cuts: keep removing, from highest to lowest value, until a package fits.
3. Name each package (an aspirational top tier; a bottom tier called "the minimum"), and close the minimum with a question whose natural answer confirms it.
4. After each step ask whether it feels fair.

Formula for each step:
> Without **[feature]**, it's **[lower price]**. How about that?

### 3. Temperature check and switching
After two declined feature downsells, ask for a 1–10 rating. 8 or above: they want it but timing is the issue → `mm-payment-downsells`. 7 or below: ask what a 10 would look like and recombine features. Alternating between payment and feature downsells, without pressure, finds a yes for most qualified buyers.

### 4. Rules of trade
- A downsell is a trade: if price comes down, something is given up (a feature, or a barter such as reviews, a testimonial or introductions).
- If they want to pay less **now**, use a payment plan; if they want to pay less **overall**, use a feature downsell; never haggle on the same package.
- Remove the guarantee as one of the steps if the offer has one.
- Pre-build the common combinations so reps choose from a menu instead of improvising.

### 5. Current customers
Before a customer cancels because they don't use a feature, offer a cheaper plan without it. For those who decline all done-for-you options, a free orientation that ends with a do-it-yourself offer keeps the relationship.

### 6. Effect on 30-day cash
Package prices × scenario take rates vs the full offer alone, from supplied figures.

## Output Format

```md
# MM_FEATURE_DOWNSELL.md

## 1. Feature Table
| Component | Delivery cost | Value to customer (basis) | Reducible how |

## 2. Downsell Ladder (named packages)
| Step | Package name | Removed | Price proposal | Purpose |

## 3. Conversation Structure and Temperature Checks

## 4. Barter Options

## 5. Downsells for Current Customers

## 6. 30-Day Effect (scenarios labelled)

## 7. Proposals, Unknowns and Holds
```

## Quality Rules

- Never sell the identical package for less; every lower price removes something.
- Each package must still deliver a real result; the minimum is small, not useless.
- Keep the customer's interest first: guide, don't argue.
- Perceived-value rankings are inferred unless the owner supplies customer evidence; say which.
- Prices, package names and guarantee changes are proposals until the owner approves.
- Removing a guarantee changes a material term: record it as a proposal and keep any existing customer's terms intact.
