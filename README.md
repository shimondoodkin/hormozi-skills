# Hormozi Skills

![Hormozi Skills: build the offer, keep decisions under owner control](assets/readme/hormozi-hero.svg)

**Structured AI offer workflows with review gates and owner-controlled decisions.**

**One goal, the right workflow.** Start with one question, request a precise deliverable, or build a complete offer. The orchestrator selects only relevant skills, includes CRO readiness for eligible full offer workflows, and preserves decisions that need human approval.

[![Instagram](https://img.shields.io/badge/Instagram-Follow-E4405F?logo=instagram&logoColor=white)](https://www.instagram.com/nir_theceo)
[![X](https://img.shields.io/badge/X-Follow-111111?logo=x&logoColor=white)](https://x.com/NirAppelton)
[Personal website: nirappelton.com (coming soon)](https://nirappelton.com)

![License](https://img.shields.io/badge/license-MIT-blue)
![Claude Code](https://img.shields.io/badge/Claude%20Code-compatible-blueviolet)
![Platform](https://img.shields.io/badge/platform-Claude%20Code%20%7C%20Codex%20%7C%20Cursor-lightgrey)
![Inspired by](https://img.shields.io/badge/inspired%20by-Alex%20Hormozi-orange)

---

> An open-source, Hormozi-inspired skill library for Claude Code and Codex. Use standalone methods or a one-chat orchestrator to draft offers and sales materials. Controlled runs record business decisions, review obligations, and structural validation findings. Drafts do not constitute verified commercial claims or publication approval.

---

## Start here: one sentence is enough

![Two ways to start: guided for people who do not know what to ask, or focused for people with a precise task](assets/readme/choose-your-path.svg)

**You don't need to know the names of the skills.** After installing the library, describe the goal in ordinary language:

| I'm starting with... | Say this | What happens |
|---|---|---|
| **No idea where to begin** | "I have a business idea. Help me figure out where to start." | One useful question, then the smallest relevant offer route |
| **An existing offer** | "My offer isn't converting. Find what is wrong first." | Diagnose before rewriting, then work on affected stages only |
| **A complete offer project** | "Build my offer and the sales assets from my business facts." | Full selected upstream → downstream waterfall, including CRO readiness |
| **One precise task** | "Write five hooks for this approved offer." | Only the hooks skill and common evidence checks |
| **A page or checkout issue** | "Review this screenshot and Clarity data for conversion problems." | CRO Page Optimizer directly, without rebuilding the offer |

**The rule:** **Small question = small workflow. Full offer = full selective waterfall.** Each specialist's method is loaded only when needed. Even a full run never automatically loads all 18 business skills.

[**Start Here guide**](docs/START_HERE.md) · [Adaptive routing and token discipline](references/adaptive-routing.md) · [Quick Start installation](#quick-start)

**Activation note:** Natural-language skill discovery depends on the host and is not guaranteed. In Claude Code, use the installed skill menu if needed; in Codex use its installed skill selector (such as `$hormozi-orchestrator`), and in ChatGPT use `@` if that skill is available. A short `/offer` alias is still a proposal, not a currently supported command.

---

## The Problem

Building a compelling offer is hard. Most founders, coaches, and consultants either:

- Write vague offers that don't convert — *"I help people grow their business"*
- Price wrong — too low to be taken seriously, too high without justification
- Skip the sales layer entirely — no hooks, no pitch, no landing page copy

**hormozi-skills** provides a structured workflow: 18 business skills including `cro-page-optimizer`, a `hormozi-orchestrator` entry skill, five specialist role definitions, and output validation. The orchestrator requests specialist delegation when available; actual execution and any fallback must be reported, not assumed.

---

## CRO is part of the offer waterfall by default

![Offer -> sales -> automatic CRO gate -> QA, with owner-approved upstream feedback](assets/readme/cro-waterfall.svg)

The V1 **full orchestrator** instructions include an **evidence-led CRO readiness check downstream** of offer/value/pricing and sales drafts. They say you do **not** need to say "run CRO" for an eligible full-offer request, and direct the root to write `output/CRO_REVIEW.md` before the final summary and checker. The check asks: Is the buyer's next action clear? Are material terms and proof credible? Is there an actual friction barrier to fix before testing copy?

This V1 routing is an instruction-level obligation, observed in a bounded fictional full-offer run, not a universal runtime guarantee. The helper plans eligibility and depth; the checker cannot detect a root that omits CRO from the brief entirely. In ready mode with valid brief and run state records, existing manifest and file checks require `CRO_REVIEW.md` once requested. No measured token savings follow from this routing rule: the corrected full-offer run used more tokens than the original.

| Offer situation | Automatic CRO result |
|---|---|
| Live website, checkout or form | Evidence-led page and funnel audit if source is accessible; otherwise report missing evidence |
| New online offer, no page yet | Conversion-readiness preflight; never claim measured drop-off or visual QA |
| Offline/referral-led offer | Buyer-handoff review; mark irrelevant SEO and page checks `NOT APPLICABLE` |
| One focused skill task | No heavyweight waterfall; run the requested task only |

**Waterfall:** market (when needed) -> offer -> value -> pricing feasibility -> owner decisions -> sales drafts -> **CRO fix/test/hold gate** -> downstream revalidation -> SUMMARY -> structural QA. A CRO finding can reopen an affected upstream step, but **never silently change approved pricing, claims, guarantees, eligibility or scope**; dependent artifacts and review receipts must be rechecked.

**Run the CRO skill directly:** Select `cro-page-optimizer` where installed, or ask: *"Audit this landing page and find the first barrier to conversion using my screenshots and analytics."* It can also review organic search-intent match and propose a properly isolated A/B test.

See [CRO skill method](skills/cro-page-optimizer/SKILL.md), [public six-gate framework](skills/cro-page-optimizer/references/CRO_FRAMEWORK.md) and [waterfall contract](references/cro-waterfall.md).

---

## Tested behavior and known limits

The skills have been exercised with a **fictional example business**, not with verified customer outcomes. The results below describe observed behavior, not a guarantee that every host or business will behave identically.

| Capability | What was observed | Important boundary |
|---|---|---|
| **Guided start** | The assistant asked one useful question instead of launching every skill | The complete beginner journey and persistent resume were not proven |
| **Focused request** | A five-hook request returned exactly five hooks using only the relevant skill | No unrelated offer waterfall or CRO file was generated |
| **Full offer workflow** | The orchestrator produced a provisional offer, ran a CRO readiness check without being asked for CRO, and preserved all seven identified business/review obligations at first completion | The fictional output correctly remained `HELD`; that is not permission to publish |
| **Standalone CRO** | The optimizer flagged planted mobile overflow, a delayed form submission and unsupported proof in supplied HTML | Native browser rendering was unavailable; synthetic analytics do not establish causality |
| **Automated checks** | The reviewed source passed Windows and Ubuntu CI with 342 tests and one platform-specific skip on each OS | Green code tests are not independent business validation or a plugin distribution guarantee |

**Still unproven:** differentiated native specialist execution, automatic CRO enforcement when a host omits the CRO declaration entirely, live browser screenshots in the tested host, measured token savings and authenticated sales-copy approval. Review receipts are records, not proof that a separate authorized reviewer actually signed off.

For a supervised first run, see the [operator guide](docs/OPERATING_GUIDE.md). For implementation behavior, see the [adaptive routing reference](references/adaptive-routing.md) and [CRO waterfall](references/cro-waterfall.md). The repository's test files and QA archives retain detailed engineering evidence separately from this getting-started guide.

### How the system works

![Illustrated workflow: brief, orchestrator, draft assets, and checks with HELD or structural READY outcomes](assets/readme/workflow-illustrated.svg)

**Independent-review floor:** Controlled sales artifacts keep review holds even when an author marks `high_risk` false or leaves it out. Missing/failed/stale/same-context receipts do not satisfy separate-context review. See the [review policy](references/orchestration.md) and [validation evidence](docs/SEVEN_HOLD_VALIDATION.md).

**Commercial-hold floor:** For controlled priced offers, including normal Stage A/B/D ready-mode runs, the read-only checker derives separate refund/cancellation and delivery-cost/financial-feasibility holds from structured `OFFER_DECISIONS`. Unknown or proposed terms do not become approved because a free-text blocker is generic or the workflow is already `HELD`. Stage C/E work without a requested or manifested pricing artifact or active final-feasibility task is outside this specific floor. Authorization and evidence references are cooperative metadata, not authenticated approval or proof of profitability.

A `READY` check is structural only. Pricing, guarantees, eligibility, claims, publication and external business actions remain under the owner's control.

---

## Quick Start

> **Install this fork:** The source below is `simpliolabs/hormozi-skills`. The original project by [Alex Smedile](https://github.com/alexsmedile/hormozi-skills) retains its attribution and MIT license.
>
> **Latest-source check:** Clone the current `main` branch for the capabilities described here, then verify the installed skill files and commit. The plugin and marketplace manifests still say `1.1.1`; a cached marketplace install might not match this source. A new versioned plugin distribution has not been verified.

### Claude Code

Add the marketplace, then install the plugin:

```bash
/plugin marketplace add simpliolabs/hormozi-skills
/plugin install hormozi-skills@hormozi-skills
```

Then invoke the `hormozi-orchestrator` agent or skill, or a specific business skill.

### Codex

Register the marketplace (a local clone of this repository, or its GitHub source), then install. The marketplace root is the repository root:

```bash
codex plugin marketplace add <path-to-clone-or-repo>
codex plugin list --available
codex plugin add hormozi-skills@hormozi-skills
```

Use the `hormozi-orchestrator` skill as the one-chat entry. If your Codex build does not discover it automatically, invoke it manually by naming the absolute path to its `SKILL.md` in your prompt. Non-interactive runs use `codex exec "<prompt>"`, and an interrupted run continues in the same session with `codex exec resume --last "<prompt>"` (both subcommands are listed by `codex exec --help`). Automatic activation and model/effort switching are not promised. The optional `.codex/` role adapters apply only when you work inside a trusted checkout of this repository; they are not copied into your project and do not register roles for a plugin installed elsewhere.

### Manual Install

If you want the raw skill files instead of the plugin flow:

```bash
# Clone the skill library
git clone https://github.com/simpliolabs/hormozi-skills.git
cd hormozi-skills

# Copy skills, agents AND the shared assets the skills load by plugin_root
cp -r skills/ agents/ references/ contracts/ scripts/ ~/.claude/
pip install -r requirements-qa.txt   # only for the optional output check
```

Skills and agents resolve `<plugin_root>/references/...` and `<plugin_root>/scripts/check_outputs.py` from their own base path, so `references/`, `contracts/` and `scripts/` must sit beside `skills/` and `agents/`. Output always goes to your project's `output/`, never into `~/.claude/`.

> [!TIP]
> Describe your business in plain language — rough idea, brain dump, or existing offer. The orchestrator interviews you, detects your stage, and builds everything from there.

---

## 📦 What You Get

The 11 business-content files below are generated as applicable. Controlled multi-step runs also produce `output/SUMMARY.md`, state, checkpoint, and QA records; not every focused request generates every artifact:

| File | What's Inside |
|------|--------------|
| `MARKET_RESEARCH.md` | Niche and pain analysis, with source-backed signals where available; missing market validation stays explicit |
| `OFFER.md` | Full Grand Slam Offer — avatar, obstacles, solution map, value stack |
| `OFFER_ANGLES.md` | 8 positioning angles, ranked |
| `OFFER_AUDIT.md` | Score per dimension + priority fixes |
| `VALUE_PERCEPTION.md` | Improved naming, packaging, framing |
| `BONUS_STACK.md` | Objection-killing bonus structure with perceived value |
| `PRICING.md` | Value-anchored price, tiers, justification story |
| `OBJECTIONS.md` | Hidden beliefs, belief shifts, DM-ready responses |
| `PITCH.md` | Short / medium / long pitch versions |
| `HOOKS.md` | 30+ hooks across 10 types, ranked |
| `LANDING_PAGE.md` | Full landing page copy, section by section |

---

## 🧠 Skills Library

Use any skill standalone — no orchestrator needed:

| Skill | Purpose |
|-------|---------|
| `hormozi-offer` | Build a Grand Slam Offer from scratch → `OFFER.md` |
| `hormozi-pitch` | Pitch deck and sales narrative |
| `hormozi-hooks` | Hook and headline generation (30+ hooks) |
| `audit-offer` | Score and rewrite an existing weak offer |
| `bonus-stack` | Build a bonus stack that kills objections |
| `business-model` | Choose and structure the right business model |
| `dfy-dwy-diy` | Frame offer as DFY / DWY / DIY tiers |
| `effort-reduction` | Reduce perceived effort in the offer |
| `idea-to-product` | Turn rough idea into productized offer |
| `landing-page-copy` | Generate landing page copy from an existing offer |
| **`cro-page-optimizer`** | **Evidence-led SEO, mobile UX, funnel friction and A/B planning; default downstream gate in full offer runs** |
| `market-research` | Research market pain and demand signals |
| `objection-destroyer` | Map and neutralize common objections |
| `offer-angles` | Generate multiple positioning angles |
| `pricing-strategy` | Price anchoring and packaging |
| `productize` | Productize a service business |
| `value-accelerator` | Increase perceived value |
| `value-perception` | Improve how value is communicated |

> [!TIP]
> Skip the orchestrator and call any skill directly: `/audit-offer`, `/pricing-strategy`, `/landing-page-copy` — each works standalone with no prior context needed.

---

## 🔀 Agent System

```
hormozi-orchestrator
├── sub-market    → MARKET_RESEARCH.md
├── sub-offer     → OFFER.md + OFFER_ANGLES.md
├── sub-value     → OFFER_AUDIT.md + VALUE_PERCEPTION.md + BONUS_STACK.md
├── sub-pricing   → PRICING.md + OBJECTIONS.md
└── sub-sales     → PITCH.md + HOOKS.md + LANDING_PAGE.md
```

**Dependency order:** market → offer → (value ∥ pricing) → sales

The orchestrator selects tasks based on the owner's stage. It requests native specialist delegation where available, and must record refusal, fallback or unknown execution instead of claiming agents ran.

---

## 📣 $100M Leads Module

A second, independent pipeline built from Alex Hormozi's *$100M Leads*: how to get engaged leads with the Core Four (warm outreach, free content, cold outreach, paid ads), scale them with More-Better-New and the Rule of 100, and add lead getters (customers, employees, agencies, affiliates). Every method skill carries the same Evidence & Authority Preflight. The book principles are paraphrased in `skills/leads-orchestrator/references/leads-key-points.md`.

Start with: *"I need more leads. Help me figure out what to do first."* or call one skill directly, such as `/leads-warm-outreach`. If `output/OFFER.md` exists from the offer pipeline, the leads orchestrator reuses it.

| Skill | Purpose |
|-------|---------|
| `leads-orchestrator` | Entry point: one question at a time, stage A-E, runs only the needed stages → `LEADS_SUMMARY.md` |
| `leads-roadmap` | Core Four grid, roadmap level and the one bottleneck → `LEADS_ROADMAP.md` |
| `leads-lead-magnet` | Narrow problem, magnet type and delivery, name tests, two-part CTA → `LEAD_MAGNET.md` |
| `leads-warm-outreach` | Contact list, personalized openers, referral-style offer, free-first ramp → `WARM_OUTREACH.md` |
| `leads-content` | Hook-Retain-Reward units, topic bank, give-to-ask plan, platform strategy → `CONTENT_PLAN.md` |
| `leads-cold-outreach` | Lists, personalization, big fast value, volume and unit economics → `COLD_OUTREACH.md` |
| `leads-paid-ads` | Targeting, callout-value-CTA ads, test/scale budgets, LTGP:CAC, client-financed acquisition → `PAID_ADS.md` |
| `leads-more-better-new` | Rule of 100, funnel constraint, weekly split tests, what to add next → `SCALE_PLAN.md` |
| `leads-advertising-plan` | One-page daily plan, Rule of 100 or Open to Goal → `ADVERTISING_PLAN.md` |
| `leads-referrals` | Referral rate vs churn, goodwill levers, seven ways to ask → `REFERRALS.md` |
| `leads-employees` | Recruit with the internal Core Four, Document-Demonstrate-Duplicate, lead-team ROI → `LEAD_TEAM.md` |
| `leads-agencies` | Learn-then-insource agency model and selection scorecard → `AGENCY_PLAN.md` |
| `leads-affiliates` | Find, qualify, pay (tiered max CAC), launch and integrate affiliates → `AFFILIATES.md` |
| `leads-launch` | Whisper-tease-shout launch calendar and asset kit → `LAUNCH_PLAN.md` |

```
leads-orchestrator
├── sub-leads-foundation → LEADS_ROADMAP.md + LEAD_MAGNET.md
├── sub-leads-channels   → WARM_OUTREACH.md + CONTENT_PLAN.md + COLD_OUTREACH.md + PAID_ADS.md
├── sub-leads-scale      → SCALE_PLAN.md + ADVERTISING_PLAN.md
└── sub-leads-getters    → REFERRALS.md + LEAD_TEAM.md + AGENCY_PLAN.md + AFFILIATES.md + LAUNCH_PLAN.md
```

**Dependency order:** foundation → channels → (scale ∥ getters). The leads module writes plans and drafts only; it never sends, posts or buys ads. It does not use the offer pipeline's run records or checker, which govern offer terms.

---

## 💰 $100M Money Models module

Sequences offers so a new customer's **first-30-day gross profit covers what it cost to acquire them** (from *$100M Money Models*: attraction → upsell → downsell → continuity). Start with `money-model-orchestrator`, or call any `mm-` skill on its own. Price, guarantee, refund and contract changes stay proposals until the owner approves them; unknown costs stay unknown.

| Skill | Purpose | Output |
|-------|---------|--------|
| `mm-unit-economics` | CAC vs 30-day gross profit, offers by type, next-problem chain | `MM_UNIT_ECONOMICS.md` |
| `mm-attraction-incentives` | Win Your Money Back, Giveaways | `MM_ATTRACTION_INCENTIVES.md` |
| `mm-attraction-framing` | Decoy Offer, Buy X Get Y Free, Pay Less Now or Pay More Later | `MM_ATTRACTION_FRAMING.md` |
| `mm-upsell-offers` | Classic and Menu upsells | `MM_UPSELLS.md` |
| `mm-anchor-rollover-upsells` | Anchor and Rollover upsells, win-backs | `MM_ANCHOR_ROLLOVER.md` |
| `mm-payment-downsells` | Payment Plan ladder, Trial with Penalty | `MM_PAYMENT_DOWNSELLS.md` |
| `mm-feature-downsell` | Lower the price by changing what they get | `MM_FEATURE_DOWNSELL.md` |
| `mm-continuity-offers` | Continuity Bonus, Continuity Discount, Waived Fee | `MM_CONTINUITY.md` |
| `mm-billing-retention` | Billing cadence, failed payments, cancellation and exit conversations | `MM_BILLING_RETENTION.md` |
| `mm-build-money-model` | Assemble the sequence in stages, 30-day feasibility, rollout order | `MM_MONEY_MODEL.md` |
| `mm-money-model-audit` | Checklist audit of an existing model, ranked fixes | `MM_AUDIT.md` |
| `money-model-orchestrator` | One-question-at-a-time entry point for the whole module | `MONEY_MODEL_SUMMARY.md` |

```
money-model-orchestrator
├── sub-mm-economics   → MM_UNIT_ECONOMICS.md + MM_AUDIT.md (first), MM_MONEY_MODEL.md (last)
├── sub-mm-attraction  → MM_ATTRACTION_INCENTIVES.md / MM_ATTRACTION_FRAMING.md
├── sub-mm-ascension   → MM_UPSELLS.md, MM_ANCHOR_ROLLOVER.md, MM_PAYMENT_DOWNSELLS.md, MM_FEATURE_DOWNSELL.md
└── sub-mm-continuity  → MM_CONTINUITY.md / MM_BILLING_RETENTION.md
```

| Agent | Role |
|-------|------|
| `money-model-orchestrator` | Interviews the owner, detects stage A–E, runs only the needed stages, writes `MONEY_MODEL_SUMMARY.md` |
| `sub-mm-economics` | Unit economics, audit, final assembly and feasibility |
| `sub-mm-attraction` | Attraction offers |
| `sub-mm-ascension` | Upsells, then downsells |
| `sub-mm-continuity` | Continuity offers and billing/retention |

**Dependency order:** unit economics → attraction → upsell/downsell → continuity → assembly. It can read an existing `OFFER.md` / `PRICING.md` from the offer workflow once the owner confirms they are current. The method summary lives in `skills/money-model-orchestrator/references/money-models-key-points.md` (paraphrased; no book text).

---

## ⚙️ How It Works

1. **Intake** — give the orchestrator anything: a raw idea, existing offer, brain dump, or sales page
2. **Interview** — focused questions one at a time, each with a suggested answer
3. **Stage detection** — classifies your situation (Stage A–E), shows which subagents will run
4. **Delegation** — requests specialists in dependency order where supported, recording any observed fallback or refusal
5. **Automatic CRO gate** — after accepted sales drafts, reviews the offer-to-conversion path or marks unavailable page evidence; can request an owner-approved upstream fix
6. **Summary and checks** — produces `output/SUMMARY.md` with an offer paragraph, key decisions/holds, a chosen hook, and exactly three prioritized owner actions, then runs structural validation and reports HELD findings honestly

---

## Repo Structure

```
hormozi-skills/
├── skills/     # 18 offer methods + orchestrator + create-plugin; 13 leads-* methods + leads-orchestrator; 11 mm-* methods + money-model-orchestrator
├── agents/     # Offer orchestrator + 5 subagents; leads-orchestrator + 4 sub-leads-*; money-model-orchestrator + 4 sub-mm-*
├── references/ # Shared workflow, evidence and feasibility contracts
├── contracts/  # JSON schemas for run records
├── scripts/    # check_outputs.py local acceptance checks
├── .codex/     # Optional Codex role adapters (trusted checkout only)
├── output/     # Generated offer documents (starts empty)
└── input/      # Drop existing offers, notes, or sales pages here
```

---

## Safe first use

Start with a **supervised, non-public** offer draft using verified inputs. Invoke `hormozi-orchestrator` in an installed checkout or use a focused skill. Review `output/CRO_REVIEW.md` (in full offer runs), `output/SUMMARY.md`, `output/CHECKPOINT.md`, `output/QA_REPORT.md`, and the output checker's findings. Resolve or disclose unresolved business and independent-review obligations before any external use. The checker does not automatically verify market reality.

See [Operator guide](docs/OPERATING_GUIDE.md) for a first-run checklist, limitations and release boundaries.

---

## Who This Is For

- Founders, coaches, consultants, and freelancers building offers
- Anyone applying Hormozi's methodology who wants AI execution, not just AI advice
- Coding agents running offer-generation pipelines

## Who This Is Not For

- Generic copywriters looking for fill-in-the-blank templates — this thinks, it doesn't just fill
- Developers needing a code library — this is prompt-based, agent-native
- People seeking publication-ready commercial claims without verifying the underlying business facts and approvals

---

## Frameworks

Built on Alex Hormozi's offer methodology from *$100M Offers* and *$100M Leads*:

- Grand Slam Offer construction
- Value Equation: (Dream Outcome × Perceived Likelihood) / (Time Delay × Effort and Sacrifice)
- Obstacle → solution reversal
- Value stack and bonus engineering
- Guarantee design (unconditional / conditional / effort-based)
- Price anchoring and perceived value
- Hook architecture (pattern interrupt, identity, outcome, curiosity)

---

## Who builds and maintains this fork?

**Original project:** [Alex Smedile](https://github.com/alexsmedile) created the original Hormozi Skills project. The original MIT copyright and attribution are retained. This is a fork, not a claim to have authored the upstream library.

**This fork:** [Simpliolabs](https://github.com/simpliolabs) maintains this repository. **Nir Appelton** provides project direction for offer workflows, orchestration review gates and practical usage. Contributions and change history are available in the repository's Git history.

**Why we're working on it:** To make AI-assisted offer creation more practical, transparent, and accountable to the business owner. It should produce useful drafts and preserve decisions requiring human review, rather than imply that unverified business claims have been proven.

**Connect with Nir Appelton**

- Website: [nirappelton.com](https://nirappelton.com) **(coming soon)**
- Instagram: [@nir_theceo](https://www.instagram.com/nir_theceo)
- X: [@NirAppelton](https://x.com/NirAppelton)

### What this fork does not claim

This is not an official Alex Hormozi product or an endorsement. The recorded first-completion acceptance used a bounded fictional workflow, not real customer results. Business validation, authenticated sales-copy review, differentiated native specialist dispatch, automatic CRO eligibility enforcement when root omits its declaration, and measured token efficiency remain unproven. Business decisions and publication remain with the owner.

---

## Credits

Original author: [Alex Smedile](https://github.com/alexsmedile). Fork maintenance: [Simpliolabs](https://github.com/simpliolabs), with project direction by [Nir Appelton](https://nirappelton.com) (personal site coming soon). Inspired by Alex Hormozi's publicly described frameworks; not affiliated with or endorsed by Alex Hormozi. Licensed under [MIT](LICENSE).
