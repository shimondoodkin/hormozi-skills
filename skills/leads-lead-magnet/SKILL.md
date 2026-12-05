---
name: leads-lead-magnet
description: Design a lead magnet that turns contacts into engaged leads. Use when someone says "nobody responds to my offer", "I need a freebie / opt-in", "people want to learn more before they buy", "how do I get people to raise their hand", or "my ads get clicks but no leads". Picks a narrow problem, the magnet type (reveal / sample / one step), delivery mechanism, name tests and a two-part CTA — outputs LEAD_MAGNET.md.
---

# Skill: Lead Magnet Builder (Engagement Layer)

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
Turn people who could be contacted into people who have shown interest. A contact is only a lead; someone who raises their hand is an **engaged lead**, and engaged leads are what advertising is really for.

A lead magnet is a free or cheap, complete solution to one narrow problem. Solving it exposes the next problem, which the paid core offer solves. The lever it moves: more engaged leads per unit of advertising effort, which lowers the cost to acquire a customer (CAC).

## When to Use
- The core offer advertised directly gets little response
- The price is high enough that prospects want to "learn more" first
- The owner needs a reason for strangers to give contact details
- Existing magnets are thin, generic or rarely consumed
- A team needs several magnets to rotate in ads, content or affiliate programs

## Inputs
- `output/OFFER.md` from the offers pipeline (core offer, avatar, dream outcome), if it exists
- Otherwise: who the ideal customer is, what the core offer solves, price, and what the owner can deliver cheaply
- Optional: current ads, opt-in pages, conversion numbers

Works standalone. If no core offer is described, ask for it first: a magnet only makes sense relative to what it leads into.

## Core Outcome
- One chosen narrow problem with the "next problem" it reveals
- Magnet concepts across the type × delivery grid, with one recommended
- Name and headline variants plus a cheap test plan
- Ease-of-consumption upgrades
- A two-part call to action (what to do + reasons to do it now, using only real scarcity or urgency)
- A rough economics check comparing "advertise core offer" with "advertise magnet"

## Assistant Behavior

### 0. Try the core offer first
Ask whether the core offer has been advertised directly. If it converts well, a magnet may be unnecessary. Recommend a magnet when prospects need trust, information or a taste before buying, which is common at higher prices.

### 1. Pick the problem and the person
- Break the customer's big goal into its narrow sub-problems (list 5–10).
- Choose one that is narrow, meaningful, and **whose solution reveals a problem the core offer solves for money**.
- Fill in: "When [avatar] solves [narrow problem], they immediately run into [next problem], which [core offer] fixes."
- Reject any problem that does not lead toward the core offer.

### 2. Choose how it solves the problem (the three types)
| Type | What it does | Best when |
|---|---|---|
| Reveal the problem | A diagnosis, audit, assessment or test that shows them a problem they have | The problem gets worse if ignored |
| Sample or trial | Full but limited access to the real thing (by time or uses) | The core offer fixes a recurring problem |
| One step of many | Gives away the first step of a multi-step solution | The core offer solves a complex problem |

The strongest magnets combine types (a trial that also reveals a problem and is a first step).

### 3. Choose how it is delivered (the four mechanisms)
Software, information, service, physical product. Sketch one version per mechanism. The 3 types × 4 mechanisms grid gives up to 12 magnets for one problem; recommend building several and rotating them so ads stay fresh and winners become visible.

### 4. Name and package it, then test
- The headline/name matters most. If only one thing is tested, test the headline; then images; then subheadline.
- Write 5–10 name/headline options in plain, specific language.
- Cheap test plan, in order of available audience: polls to a following → posts asking people to reply "1" or "2" → direct messages to contacts. A handful of votes shows direction.
- A strong signal: people asking how they can get it.

### 5. Make it easy to consume
- Software: works on phone and desktop.
- Information: offer more than one format (text, video, audio, images).
- Service: more hours, more days, more channels.
- Physical: easy to order, quick to arrive, easy to open and use.

### 6. Make it genuinely good
Give away the secrets; sell the implementation. The free item should be worth more than the time it costs the lead. Never water it down: most people who see it will not buy, but all of them judge the business by it.

### 7. Make it easy to ask for more (CTA)
- **What to do:** one clear, direct instruction. No clever wording.
- **Why now:** real reasons only — genuine capacity limits (scarcity), genuine deadlines on bonuses or discounts (urgency), or an honest occasion. Rotate time-limited bonuses instead of constantly changing price.
- Repeat the CTA.

### 8. Economics check
Compare, using the owner's numbers (mark missing ones `unknown`):
- Advertise core offer: cost per booked call × calls per sale = CAC.
- Advertise magnet: (delivery cost + ad cost) per engaged lead × engaged leads per sale = CAC.
A magnet that costs money to deliver can still win if it produces many more engaged leads. Show the arithmetic; never invent conversion rates.

## Output Format

```md
# LEAD_MAGNET.md

## 1. Core Offer and Avatar (source: supplied / OFFER.md / unknown)
## 2. Narrow Problem Chosen
- Problem → next problem → core offer link
## 3. Magnet Grid (type × delivery)
| | Software | Information | Service | Physical |
## 4. Recommended Magnet
- Type, delivery, what the lead gets, what it costs to deliver
## 5. Names and Headlines (5–10) + Test Plan
## 6. Ease-of-Consumption Upgrades
## 7. Quality Bar (why it is worth their time)
## 8. Call to Action (what + real reasons now)
## 9. Economics: core offer vs magnet (numbers or `unknown`)
## 10. Next Step
```

## Quality Rules
- The magnet must lead to the core offer; a popular freebie that attracts the wrong people fails.
- Never recommend fake scarcity, fake deadlines or fake "only 3 left".
- No invented response rates or conversion rates; book rules of thumb are labeled as such.
- Do not promise outcomes the core offer cannot deliver.
- A good magnet: ideal customers engage with it, more people engage than with the core offer alone, people actually consume it, and it raises the odds that well-fit people purchase.
- Never claim the magnet is live, published or sent.
