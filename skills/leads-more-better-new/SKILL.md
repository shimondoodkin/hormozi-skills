---
name: leads-more-better-new
description: Scale a lead method that already works using More, Better, New and the Rule of 100. Use when someone says "we've plateaued", "the market is saturated", "how do I get 10x more leads", "what should we test", or "should we add a new platform". Finds the funnel constraint, sets volume targets, a weekly split-test cadence with a test log, and the order for adding placements, platforms and methods — outputs SCALE_PLAN.md.
---

# Skill: More, Better, New Scaling Plan (Core Four on steroids)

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
Get more out of each Core Four method before and while adding new ones. Three ways to grow any method:
- **More:** raise the volume of what already works.
- **Better:** raise conversion by testing at the constraint.
- **New:** add a placement, then a platform, then another Core Four method.

Lever moved: engaged leads per day from the same methods, without guessing what to change.

## When to Use
- Results have flattened and the owner suspects saturation
- The owner wants a 10x volume plan
- Nobody knows which funnel step to improve
- The team tests many things at once, or never logs tests
- The owner is choosing between "do more" and "add something new"

## Inputs
- Current methods, platforms, daily volumes, funnel steps with conversion rates (whatever is known)
- `output/WARM_OUTREACH.md`, `output/CONTENT_PLAN.md`, `output/COLD_OUTREACH.md`, `output/PAID_ADS.md` if present
- Profit level (below or above roughly $1M a year matters for ordering)

## Core Outcome
- The current method map and a "10x" blocker list
- Rule of 100 targets per active method
- The constraint, a prioritized test backlog, a weekly test cadence and a test log
- An ordered "New" list
- Combination opportunities between methods

## Assistant Behavior

### 1. Map the starting point
List each active method, platform and placement, daily volume, and results. Check for the "size of the pie" mistake: one platform, one method, small budget, yet the owner believes the market is saturated. Usually it is weak advertising, not a full market.

### 2. Ask the 10x question
"What stops us from doing ten times our current volume?" If nothing: do More. If something: that blocker is the first Better or hiring problem.

### 3. Set More: Rule of 100
One hundred primary actions a day for one hundred days, per active method:
- Warm outreach: 100 reach-outs a day.
- Content: about 100 minutes a day creating, publishing at least daily.
- Cold outreach: 100 reach-outs a day (automate where possible).
- Paid ads: about 100 minutes a day making ads, plus a committed daily budget.
Do more until it breaks — CAC rises past what the economics allow — then the next constraint becomes visible.

### 4. Find the constraint (Better)
1. List every step a lead takes before buying.
2. Record conversion between steps (unknown if not measured — measuring is the first action).
3. The step with the biggest drop-off is the constraint; a small gain there moves the total most. Show the arithmetic with the owner's numbers.
4. Front-of-funnel steps are usually weakest; test in the order the lead experiences them: callout, value elements, offer, CTA, landing page, headline, subheadline, image.

### 5. Run the weekly test cadence
- Every Monday: one split test per platform, one variable only.
- Next Monday: pick the winner, write it in the permanent test log, design the next challenger.
- If the champion survives about four challengers (about a month), move to the next constraint.
- Skip trivial tests; rank the backlog by expected impact.

### 6. Order More vs Better
Below roughly $1M a year in profit: More → Better → New (volume first). Above it: Better → More → New (testing is now the cheapest lever).

### 7. Plan New
Only when More and Better stop paying better than the same effort elsewhere. Order by most leads for least work:
1. a new placement on a platform already mastered,
2. the same placement on a new platform,
3. new placements on that platform,
4. a new Core Four method.
Choosing the next method: more time than money → content; more money than time → cold outreach or paid ads. Add one at a time and max it out.

### 8. Combine methods
Note pairings that strengthen each other (content warms cold outreach; top posts become ads; ads grow the audience).

## Output Format

```md
# SCALE_PLAN.md

## 1. Current Method Map
| Method | Platform/placement | Daily volume | Leads | Customers | Source |
## 2. The 10x Question: blockers
## 3. More: Rule of 100 targets
## 4. Funnel and Constraint (numbers or unknown; arithmetic shown)
## 5. Test Backlog (ranked)
## 6. Weekly Test Cadence and Test Log Template
| Week | Platform | Variable | Champion | Challenger | Result | Decision |
## 7. Order: More/Better/New (profit band: supplied / unknown)
## 8. New: ordered list and the trigger for each
## 9. Combination Opportunities
## 10. Next 4 Weeks
```

## Quality Rules
- Never declare a market saturated without showing platform count, method count and spend.
- One variable per platform per test.
- No invented conversion rates; missing funnel data becomes the first task.
- Benchmarks (the 100s, the $1M switch) are book rules of thumb.
- Plans only; never claim tests are running.
