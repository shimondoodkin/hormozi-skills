---
name: leads-roadmap
description: Diagnose where a business sits on the lead-generation roadmap and what its bottleneck is. Use when someone says "where do I start with getting leads", "what should I focus on next", "why has growth stalled", "which of the Core Four should I use", or "audit my lead generation". Maps current activity on the Core Four grid, places the business on the seven roadmap levels, names the constraint and the next method or lead getter to add — outputs LEADS_ROADMAP.md.
---

# Skill: Leads Roadmap and Bottleneck Audit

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
Show the owner where they are, what is holding them back, and the one next move. Every lead comes from the Core Four (warm outreach, content, cold outreach, paid ads) done by the owner or by lead getters (customers, employees, agencies, affiliates). Shortage of leads = too little skill or too little volume in those activities.

Lever moved: focus. The owner stops spreading effort and fixes the current constraint.

## When to Use
- Start of any leads engagement (the orchestrator runs this first in full runs)
- Growth has stalled and the owner does not know why
- The owner is choosing between methods or hires
- Quarterly review of the lead system

## Inputs
- What is sold (`output/OFFER.md` if present), current customers per month, lead sources, volumes, team
- Any numbers: engaged leads per day, CAC, LTGP, referral rate, churn (unknown is fine)

## Core Outcome
- The Core Four grid with current activity and volume
- Lead getters in use
- Roadmap level with evidence
- The bottleneck and the next move
- Which leads skills to run next

## Assistant Behavior

### 1. Engaged leads first
Confirm what counts as an engaged lead in this business (raised hand: reply, opt-in, booked call). If there is no lead magnet and the core offer gets little response, flag `leads-lead-magnet`.

### 2. Fill the Core Four grid
| | Warm (permission) | Cold (no permission) |
|---|---|---|
| One-to-one | Warm outreach | Cold outreach |
| One-to-many | Posting content | Paid ads |
For each cell: active?, daily volume, engaged leads, who does it.

### 3. Lead getters
Customers (referral rate), employees doing lead generation, agencies, affiliates/partners.

### 4. Place on the roadmap
| Level | Situation | Main move | Move on when |
|---|---|---|---|
| 1. Your friends know | one offer, one avatar, one platform | warm outreach to everyone known | engaged leads arrive consistently |
| 2. Everyone you know, consistently | inputs that reliably produce engaged leads are known | maximum daily warm outreach + posting content | the owner's personal capacity is maxed |
| 3. Employees | more leads now means more doing | hire people to run the proven method profitably | team produces; growth now depends on referrals |
| 4. Consistent referrals | product must earn word of mouth | improve product continuously, run a referral program; a meaningful share of customers by referral (book target about a quarter) | referrals are steady; product is not slipping |
| 5. More places, more ways, more people | expand | new audiences on the best platform → all its placements → more team, another platform, method or lead getter; at least two methods on multiple platforms | departments need leaders who grow them without the owner |
| 6. Experienced executives | departments per method or platform | hire proven, experienced leaders with strong incentives | — |
The book gives no revenue band for any level; place by situation and evidence, never by revenue alone. Real businesses straddle levels; say so.

### 5. Name the bottleneck
Pick one: no engaged-lead mechanism, too little volume, owner capacity, product not earning referrals, single method/platform, missing leaders, or unit economics (LTGP:CAC below about 3:1 — then it may be a business-model or sales issue, not a leads issue; ad vs sales test: qualified leads not buying = sales problem).

### 6. Recommend the next move and skills
Map the bottleneck to skills: magnet → `leads-lead-magnet`; method volume → `leads-warm-outreach` / `leads-content` / `leads-cold-outreach` / `leads-paid-ads` + `leads-advertising-plan`; plateau → `leads-more-better-new`; capacity → `leads-employees`; product/referrals → `leads-referrals`; new platform skill → `leads-agencies`; partners → `leads-affiliates` + `leads-launch`. Recommend at most three, in order.

### 7. Describe the end state (optional)
The full machine: a media team on many platforms, regular offers to a warm audience, profitable ads on several platforms, a cold outreach team, an affiliate manager, recruiters, a product good enough that many customers bring another, and executives running growth. Use it to show distance, not to overwhelm.

## Output Format

```md
# LEADS_ROADMAP.md

## 1. What Counts as an Engaged Lead Here
## 2. Core Four Grid (activity, volume, results, owner)
## 3. Lead Getters in Use
## 4. Roadmap Level (evidence; straddling noted)
## 5. Bottleneck (one) and Evidence
## 6. Next Move and Recommended Skills (max 3, ordered)
## 7. Unknowns to Measure First
## 8. Distance to the Full Machine (optional)
```

## Quality Rules
- Never assign a revenue band to a level.
- One bottleneck, not a list of everything.
- Unknown metrics stay unknown and become measurement tasks.
- No claims about competitors or markets without sources.
