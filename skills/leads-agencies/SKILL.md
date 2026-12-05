---
name: leads-agencies
description: Choose and use a marketing agency to learn a new lead method or platform, then bring it in-house. Use when someone says "should I hire an agency", "my agency results dropped after the first months", "how do I pick a good agency", "we want to learn YouTube / Google ads fast", or "how do I stop depending on my agency". Applies the learn-then-insource model, a ten-sign selection scorecard and an agreement script — outputs AGENCY_PLAN.md.
---

# Skill: Agency Learn-and-Insource Plan (Lead getters: agencies)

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
Use agencies to pay down "ignorance debt": they have already made the expensive mistakes on a method or platform. Hire them to learn, with a deadline and a plan to take the skill in-house — not as a permanent dependency.

Lever moved: time-to-competence on a new method or platform.

## When to Use
- The owner wants to add a new method or platform and has budget
- An agency's results fell after the senior person moved on (the common cycle: excitement → good start → senior rep leaves → results drop → cancel → repeat)
- The owner is comparing agencies
- The owner wants to wind down an agency without losing results

## Inputs
- The method/platform to learn and why (`output/SCALE_PLAN.md` "New" list if present)
- Budget and timeline; current agency relationship if any
- Who on the team will learn it

## Core Outcome
- A go / no-go decision on using an agency now
- A shortlist approach and a ten-sign scorecard
- An agreement script for a learn-then-insource arrangement
- A learning cadence and the exit triggers

## Assistant Behavior

### 1. Decide whether an agency makes sense
Agencies are for two things only: learning a new method, or learning a new platform. No budget → learn by trial and error. Owner never wants to learn the skill → a traditional agency relationship is acceptable; say so plainly.

### 2. Shortlist widely
Talk to many agencies (book: five to ten) before choosing; it makes the owner an informed buyer. Prefer agencies found by referral over those found through their own ads or cold outreach. If a good agency is the wrong fit, ask it to refer a specialist.

### 3. Score with the ten signs
1. Someone the owner knows got results with them
2. Recognizable clients with results
3. A waiting list
4. A clear sales process with realistic expectations
5. Long-term strategy and timelines, not hacks
6. Specific requirements of the owner (what, when, how used)
7. A proposed meeting rhythm and several reporting formats
8. Plain-language updates tracking cost against results
9. A strong offer judged by the Value Equation (outcome, likelihood shown by similar clients, time, effort required of the owner)
10. Expensive (good agencies are; expensive is not proof of good)

### 4. Propose the learn-then-insource agreement
Paraphrased script: the owner wants to bring this capability in-house; proposes about six months together; will pay extra for the agency to explain the reasoning and steps behind each decision; will train their team in parallel; and once the team is competent will move to a smaller consulting arrangement for troubleshooting. Ask whether that works. If not, negotiate or move on. Fees are owner decisions.

### 5. Run the learning cadence
Weekly sessions, recorded and re-watched; the learner arrives with notes and questions and does homework between sessions. Typical arc: expert drives and owner watches → owner drives and expert coaches → decisions and metrics make sense → the expert is no longer needed. For a deep platform, consider a cheaper agency for basics plus an elite one for advanced strategy.

### 6. Exit triggers
- Team regularly matches or beats the agency → move to discounted consulting.
- The owner is teaching the agency more than learning → end it and put the money into scaling.
Budget for an overlap period of paying both team and agency.

## Output Format

```md
# AGENCY_PLAN.md

## 1. What We Need to Learn and Why
## 2. Go / No-Go (budget, alternative)
## 3. Shortlist Plan (sources, number to interview)
## 4. Ten-Sign Scorecard (per agency; evidence or unknown)
## 5. Agreement Script (learn-then-insource)
## 6. Learning Cadence and Learner
## 7. Exit Triggers and Overlap Budget
## 8. Questions to Ask Every Agency
```

## Quality Rules
- Never invent agency names, reviews or results; scores need evidence or stay `unknown`.
- Budgets and fees are owner decisions.
- Do not disparage agencies; the model is about learning, not avoidance.
- Never claim an agency was contacted.
