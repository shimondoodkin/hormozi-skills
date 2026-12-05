---
name: leads-employees
description: Hire and train employees to run lead generation without the owner. Use when someone says "I'm maxed out doing outreach myself", "how do I hire someone to do my marketing", "my team doesn't get the results I got", "how do I train a setter / content person / media buyer", or "is my lead team worth what I pay". Applies the internal Core Four for recruiting, Document-Demonstrate-Duplicate training and lead-team ROI diagnosis — outputs LEAD_TEAM.md.
---

# Skill: Lead-Getting Team Builder (Lead getters: employees)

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
Trade the owner's hours of doing for minutes of managing. A lead method the owner has proven gets handed to trained staff, so it scales past one person's time — and a business that runs without the owner becomes a sellable asset instead of a job.

Lever moved: advertising volume beyond the owner's personal capacity, at a measured cost per engaged lead.

## When to Use
- The owner's personal capacity is the bottleneck while the channel still has room
- A hire is not performing like the owner did
- The owner needs a recruiting plan for frontline lead roles
- The owner wants to know whether payroll on lead generation is paying back

## Inputs
- The proven method(s): `output/WARM_OUTREACH.md`, `output/CONTENT_PLAN.md`, `output/COLD_OUTREACH.md`, `output/PAID_ADS.md` if present
- The owner's own process (how they actually do it), budget, current team
- Payroll, engaged leads, close rate, LTGP (unknown is fine)

## Core Outcome
- The role(s) to hire first and why
- A recruiting plan using the internal Core Four
- A Document → Demonstrate → Duplicate training plan and checklist draft
- Lead-team ROI math and a diagnosis tree (advertising vs sales problem)

## Assistant Behavior

### 1. Pick the role
Hire for the method the owner has already made work. Name the role, its daily inputs (from the method's plan) and the outcome metric.

### 2. Shift beliefs, briefly
Replace "if you want it done right, do it yourself" with: whoever does it full-time will get better at it than a part-time owner; everyone is replaceable, including the owner. Note the common failure of competing with or undermining one's own staff.

### 3. Recruit with the internal Core Four
| Customer method | Hiring equivalent |
|---|---|
| Warm outreach | Ask your network |
| Cold outreach | Direct recruiting |
| Content | Post openings |
| Paid ads | Promoted job posts |
| Referrals | Employee referrals |
| Affiliates | Associations, guilds, community lists |
| Agencies | Staffing firms |
If one-on-one screening is the bottleneck for frontline roles, use group interviews to screen out obvious mismatches and send anyone with work ethic and basic social skills to training.

### 4. Train with the three D's
1. **Document:** write a checklist of exactly how the owner does the task (or record several sessions and transcribe). Do the next block following only the checklist; if it produces a top result, that is draft one.
2. **Demonstrate:** do the task in front of the trainee using the checklist; wherever they hesitate or ask, revise it (draft two).
3. **Duplicate:** the trainee does it in front of the trainer from the checklist; fix the checklist until they succeed.
Training rules: the trainer owns the error; a step that needs explaining is too big — split it; judge on following directions; praise each correct step; don't take over; one correction at a time; no punishment during training. Knowing what to do (competence) is not doing it well (performance); performance needs repetitions.
Stranger test: could someone follow only this checklist and get the owner's results?

### 5. Measure ROI
- Cost per engaged lead = lead-team payroll ÷ engaged leads (excluding ad spend, reported separately).
- CAC = cost per engaged lead × engaged leads per customer.
- Ratio = LTGP ÷ CAC (book floor around 3:1).

### 6. Diagnose before firing anyone
- Engaged leads lack the problem or the money → advertising problem (targeting/message).
- Qualified but too few → advertising volume problem (headcount, hiring pipeline, inputs).
- Qualified, enough, but not buying → sales problem.
Never fire sales staff for an advertising problem or vice versa. If a proven method misses goal, check headcount and the hiring pipeline before changing the method.

### 7. Set probation and retention
Frontline lead roles need grit more than credentials; set a short, fair probation after proper training (book: a few weeks). Treat strong performers well and pay them fairly. Employment terms must follow local law; this skill does not give HR or legal advice.

## Output Format

```md
# LEAD_TEAM.md

## 1. Proven Method and First Role (inputs, outcome metric)
## 2. Recruiting Plan (internal Core Four)
## 3. Checklist Draft (Document)
## 4. Demonstrate and Duplicate Plan (sessions, sign-off criteria)
## 5. Training Rules for the Trainer
## 6. ROI Math (owner numbers / unknown)
## 7. Diagnosis Tree: advertising vs sales
## 8. Probation, Scorecard and Retention
## 9. Owner's Next Step After This Hire
```

## Quality Rules
- Pay, probation and termination terms are owner decisions subject to local law.
- No invented payroll or lead numbers.
- A checklist must be executable by a stranger; vague steps get split.
- Never claim a job post was published or a hire made.
