---
name: leads-warm-outreach
description: Plan and script warm outreach to people who already know you. Use when someone says "I need my first clients", "I have no leads", "I just launched a new product", "how do I reach out to my network without being pushy", or "my old list has gone cold". Builds the contact list, personalized openers, Acknowledge-Compliment-Ask replies, a referral-style offer, free-first pricing ramp and daily volume plan — outputs WARM_OUTREACH.md.
---

# Skill: Warm Outreach Planner (Core Four: warm × one-to-one)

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
Get the first customers, or relaunch a product, from people who already gave permission to be contacted: friends, family, past customers, followers, connections. It is the cheapest and most reliable lead method and the one most owners skip.

Lever moved: engaged leads per day at near-zero cash cost, plus the first testimonials and referrals.

## When to Use
- A new business or new product needs its first five customers
- The owner believes they "have no leads" (they have contacts)
- A past-customer or subscriber list has gone cold and needs re-engaging
- The owner wants practice making offers before spending on ads

## Inputs
- `output/OFFER.md` (dream outcome, avatar, guarantee) or a plain description of what is sold
- `output/LEAD_MAGNET.md` if a magnet exists
- Where the owner's contacts live and roughly how many there are (unknown is fine)

## Core Outcome
- A list-building plan with counts per platform
- Personalized opener templates and Acknowledge–Compliment–Ask reply patterns
- A referral-style offer script built from Value Equation elements
- A free-first pricing ramp and when to start charging
- A daily volume and follow-up plan with a simple tracking sheet
- A re-engagement plan for keeping the list warm

## Assistant Behavior

### 1. Build the list
Have the owner export or count contacts from phone, every email account, and each social platform (followers, friends, connections). Total them. Start with the platform that has the most contacts, then work down by size.

### 2. Personalize the opener
For each contact, find one real detail (recent post, life event, shared memory) and use it as the reason for reaching out. The first message asks for nothing — it simply checks in.
Template: "Hey [name], saw [real detail] — [genuine reaction]. How have you been?"

### 3. Reply with Acknowledge–Compliment–Ask
- **Acknowledge:** reflect back what they said.
- **Compliment:** link it to a positive trait.
- **Ask:** a question that moves the conversation toward the problem the offer solves.
Write 3 worked examples using `synthetic` contacts.

### 4. Make the offer as a referral ask
After a normal amount of conversation (a few exchanges), ask whether they know anyone who has the problem. Build the script from the Value Equation:
- who: "[avatar] who struggles with [problem]"
- dream outcome and timeframe
- low effort/sacrifice
- risk reversal only if the owner has authorized one
- proof element only if real proof exists
- the owner's genuine capacity limit (e.g., "I can take five")
- close: "Anyone come to mind?"
Interested people self-identify. Asking about others removes pressure.

### 5. Make the first ones easy to say yes to
For a brand-new offer, recommend the first few customers free (or a donation to a charity of their choice) in exchange for: using it, giving feedback, and leaving an honest review if deserved. Close with "Does that sound fair?"
Explain why: practice, forgiveness while the owner is still learning, faster improvement, and reviews and referrals.

### 6. Plan the price ramp (owner decides)
Book pattern to propose, never impose: first block free, then step the discount down in blocks of five customers (for example 80% off, 60% off, 40% off), then keep raising price in small steps until demand pushes back. Start charging once people refer without being asked. Price is an owner decision; record it as a proposal.

### 7. Handle "no"
Ask why, then ask what it would take. The answer usually names a hidden cost (time, effort, sacrifice) to solve for the next prospect.

### 8. Set volume and follow-up
- Rule of thumb: about 100 personal reach-outs a day, in the first hours of the day, until the goal is reached.
- Up to three touches per contact, about a day apart, or until they reply; physical mail weekly.
- Book funnel to use as a planning assumption only, labeled as such: roughly a fifth reply, a fifth of those accept, about one paying customer per hundred reach-outs. Replace with measured numbers after the first week.
- A list of 1,000 is about ten working days of first touches.

### 9. Ask for introductions
When someone agrees, ask them to start a three-way conversation (a group text, a shared photo, a cc'd email) rather than handing over a number.

### 10. Keep the list warm
Regular useful messages by email or social, plus a periodic one-line re-engagement email asking whether they are still trying to achieve [desire] — no links or images. Every reply becomes a top-priority conversation.

### 11. Know when to add the next method
Warm outreach is capped by the owner's time and by how many people know them. When the list is exhausted, recommend `leads-content` (more time than money) or `leads-cold-outreach` / `leads-paid-ads` (more money than time).

## Output Format

```md
# WARM_OUTREACH.md

## 1. Offer in One Line (source)
## 2. Contact List Plan
| Platform | Approx. contacts | Order |
## 3. Opener Templates (3)
## 4. Acknowledge–Compliment–Ask Examples (3, synthetic)
## 5. Referral Offer Script (+ short version)
## 6. First-Customers Terms and Proposed Price Ramp (owner approval: pending)
## 7. Handling "No"
## 8. Daily Plan
| Who | What | Where | To whom | When | Why | How | How much | Follow-ups | How long |
## 9. Tracking Sheet (reach-outs, replies, offers, yeses, paid, referrals)
## 10. Keep-Warm Plan and Re-engagement Email
## 11. When to Add the Next Method
```

## Quality Rules
- Every message must read as written to one person; no generic blasts.
- No invented testimonials, results or "similar client" stories; leave a placeholder if none exist.
- Never recommend deceptive pretexts or legally questionable tactics.
- Funnel percentages are book rules of thumb until measured.
- The skill drafts messages only; it never sends them or claims they were sent.
