# Playbook 01: Discover and qualify

**Goal:** understand the real problem before proposing a design, and decide honestly whether AI belongs in it.

## 1. Discovery: the four buckets

Cover all four before you propose anything. Stakeholders volunteer the first and rarely the other three, so ask for them explicitly.

| Area | You're learning | Questions that work |
|---|---|---|
| **Must do** | What changes for whom if this works | What decision is slow or painful today? Who makes it? What would they do differently with a better answer? |
| **Must not do** | What it must never do | What's off-limits to say or do? What data can't leave your environment? What needs a person to sign off? |
| **Must cost** | Latency, volume, cost ceiling, technology | How fast must it respond? How many users, normally and at peak? Budget owner and ceiling? Existing cloud agreements? |
| **Must prove** | Proof obligations (in regulated work these are requirements) | What must you be able to reproduce later? Who audits this? What would convince finance it worked? |

Bring security, privacy and IT in early. Hosting, identity, retention and contracts are the slowest things to change late.

**Stakeholders to involve:** the business owner, the people who will actually use it, the data owners, security and privacy, finance, and whoever runs it afterwards.

## 2. Translation table

Experience words ("seamless", "fast", "simple") hide constraints. For each one, ask what would break the experience, and record it:

| Stakeholder statement | Implied constraint | Architectural decision | Assumption to confirm |
|---|---|---|---|
| "Answers need to be quick" | p95 ≤ N s with progress shown | Streaming; budgets on the agent loop | [A2] Users accept N s if progress is visible |

An assumption with no stakeholder source is the most dangerous kind. Log every one in `templates/assumptions-register.md`, with an ID, an owner, a date to confirm it, and what breaks if it's wrong.

## 3. Delegation map

For each step in the process, decide who should own it:
- **The model:** reading, writing, summarizing, judgment over varied inputs, choosing what to look at next.
- **Software:** anything that must be exact, repeatable or auditable: calculations, rules, permissions, data access, tests.
- **People:** anything accountable, costly or hard to undo: approvals, spending, customer contact, filings.

Write down the reason for each choice. "Can it be undone?", "What does a mistake cost?" and "Who answers for it?" usually decide it.

For each capability, also note the simplest workable delivery:
- No AI: a report, a rule or a form.
- An existing AI assistant connected to the right data, with no build.
- A custom integration through the API or an agent framework.

## 4. Qualification

**Structural or marginal?** A marginal gain does the same work faster: real, but diffuse and hard to prove. A structural gain changes the unit of work, for example from people *producing* an analysis to people *reviewing* one, and it's what anchors a business case. Lead with structural use cases.

Score each from 1 to 5:

| Factor | Question |
|---|---|
| Volume | How often does this happen? |
| Complexity | Is it rules, or does it genuinely need judgment? |
| **Measurability** | Can we measure success before we start? (**A score of 1–2 blocks the use case**) |
| Readiness | Are the data, access, owners and users ready? |

**Verdict:** go / go if (with named conditions and dates) / reshape / stop.

## 5. When you're given a written brief

Write a critique before designing. Cover:
- what's missing;
- what's risky;
- domain realities it ignores;
- what it undersells.

Each point comes with a fix.

## Pitfalls
- Designing in the first meeting.
- Accepting "fast", "accurate" or "secure" without numbers.
- Picking the most exciting use case over the most measurable one.
- Writing stakeholder guesses down as facts.
