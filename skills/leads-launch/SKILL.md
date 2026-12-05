---
name: leads-launch
description: Plan a whisper-tease-shout launch that builds engaged leads before something goes on sale. Use when someone says "I'm launching a new product", "how do I build hype before launch", "my affiliates need a launch plan", "how often should I post before launch day", or "how do I re-engage my list for a new offer". Builds the three phases, a cadence calendar counted back from launch day and a ready-to-use asset kit — outputs LAUNCH_PLAN.md.
---

# Skill: Whisper–Tease–Shout Launch Planner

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
Collect engaged leads before the offer is available, then convert them on launch day. The same plan launches a new product, re-engages a warm audience, or activates affiliates (who get the whole kit pre-built).

Lever moved: a spike of engaged leads and buyers concentrated on one date.

## When to Use
- A new product, program or lead magnet is coming
- An affiliate program needs a repeatable activation launch
- The owner wants to re-engage past customers or a quiet audience
- Launches so far have been a single announcement post

## Inputs
- `output/OFFER.md` / `output/LEAD_MAGNET.md`
- Launch date (or "unknown"), channels available (content, warm outreach, ads, partners)
- Real bonuses, real capacity limits, authorized guarantee

## Core Outcome
- A three-phase plan with goals per phase
- A cadence calendar counted back from launch day
- An asset kit (posts, messages, emails) per phase
- A launch-day sales plan

## Assistant Behavior

### 1. Whisper (curiosity — works like a callout)
Hint that something significant is coming without revealing it. Show behind-the-scenes work (visible effort makes it feel bigger). Plant questions and answer "not yet". Starting earlier makes the launch feel bigger.

### 2. Tease (value)
Reveal what it is and the launch date. Show the value elements with examples, using What (outcome, likelihood, speed, ease), Who (how others will see the buyer) and When (consequences over time). Invite people to raise a hand (waitlist, reply, early access) — these are the engaged leads.

### 3. Shout (call to action)
Specific actions for launch day. Stack real bonuses, real scarcity, real deadlines and the authorized guarantee for early buyers. Reach as many people as possible.

### 4. Build the cadence calendar (book rule of thumb, scale to the product)
| Window | Phase | Frequency |
|---|---|---|
| Until ~60 days out | Whisper | every 4–6 weeks |
| ~60–30 days out | Whisper | every 2–3 weeks |
| ~30–14 days out | Tease | weekly |
| ~14–3 days out | Tease | twice a week |
| Final 3 days | Shout | at least twice a day |
| Launch day | Shout | every few hours, more often in the final hours |
Compress proportionally for a short runway; say what was compressed.

### 5. Launch-day sales
Sell to the collected engaged leads one-to-one, by pitching the group, or by opening the cart. Assign who handles replies.

### 6. Affiliate version
Package every asset with fill-in fields for the affiliate's brand, plus the calendar, so the affiliate only has to post and send.

## Output Format

```md
# LAUNCH_PLAN.md

## 1. What Launches, When, For Whom (sources)
## 2. Phase Goals (whisper / tease / shout)
## 3. Cadence Calendar (dates or relative days)
## 4. Asset Kit
- Whisper pieces
- Tease pieces
- Shout pieces
## 5. Real Bonuses, Scarcity, Deadline, Guarantee (authorized / proposal)
## 6. Launch-Day Sales Plan
## 7. Affiliate Kit Notes (if relevant)
## 8. Post-Launch Review Metrics
```

## Quality Rules
- Scarcity, deadlines and bonuses must be real; no countdowns that reset.
- Guarantees and prices only as authorized.
- Never claim posts were published or messages sent.
