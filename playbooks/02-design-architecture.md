# Playbook 02: Design, size and check feasibility

**Goal:** the simplest design that meets the success measures, proven affordable at real volume.

## 1. Choose the level of autonomy

| Level | Shape | Fits when |
|---|---|---|
| Plain software | No model | Fixed rules, math, reports |
| Single call | One model call, maybe with tools or retrieval | One step from input to output: classify, extract, draft, explain |
| Pipeline | Fixed sequence of model and code steps (chain, branch, fan out, generate-then-check) | You can list the steps in advance |
| Agent | The model picks the next action in a loop | The steps vary case to case and mistakes are recoverable |

Walk the five factors in order: predictability, error cost, observability, latency budget, cost. The tightest constraint is the **binding factor**; write it down. One product can mix levels, for example an agent for exploration and a pipeline for approvals.

**Multiple agents:** default to one. Add a helper only for parallel independent work, isolating noisy intermediate work, or an independent check by a different prompt or model. Each handoff costs tokens, time and a place to fail.

## 2. Target architecture

Describe the system in layers, including what each layer must **not** do:

| Layer | Contains | Must not |
|---|---|---|
| Sources | Systems of record, files, APIs | Contain business logic |
| Data | Ingestion, storage, data model, quality tests | Be queried directly by users |
| Services | Metric definitions, calculators, analytics, permissions | Produce prose |
| AI | Orchestrator, tools or MCP servers, tracing | Calculate user-facing figures or skip permission checks |
| Experience | UI, approvals, exports | Reach raw data |

Add the cross-cutting pieces: identity, audit trail, monitoring and evals. Trace one request end to end.

If you build a prototype first, give each prototype component the production component it stands in for.

## 3. Context

- **System prompt:** role, rules, output format, and a short index of what the tools can do.
- **Details** are fetched on demand through tools.
- **Stable instructions** are cached.
- **Helper agents** hand back summaries, not raw data.
- **Long sessions** have a plan: compact, persist or restart.

## 4. Data

- Use an established data model for the domain when one exists.
- Put a single set of metric definitions between the data and every consumer.
- Version datasets so any answer can be reproduced.
- Keep test answer keys where the AI can't reach them.
- For prototypes, generate synthetic data with **known causes and decoys**, so accuracy is scored rather than argued about.

## 5. Sizing (run `scripts/sizing_model.py`)

1. Requests per month, normal and peak.
2. Tokens per request at p50 and p95, per component, cached vs uncached, input vs output.
3. Price per component and tier (verify current pricing).
4. Monthly cost.
5. Latency vs budget.
6. **If costs run high:** caching, smaller tool outputs, parallel tool calls and turn limits come before a cheaper model, and a cheaper model only if evals hold.

If p95 misses a target, say so and change the target or the design.

## 6. Feasibility verdict

Issue exactly one:
- **Feasible as scoped**;
- **Feasible with constraints** (name the **load-bearing constraint** and how it fails);
- **Not feasible** (name the disqualifying constraint and the scope cut that would change it).

**Test the four model properties** and name a compensating control for each:
- **Next-token prediction:** fluent isn't the same as correct. Ground answers in sources and verify them.
- **Knowledge:** training data is dated and generic. Fetch domain facts through tools.
- **Working memory:** the context window is finite and long inputs degrade. Budget and structure the context.
- **Steerability:** the model follows instructions, including bad premises. Use independent checks and rules held in code.

## 7. Business case

| Benefit | Today (measured) | Expected change | Annual value |
|---|---|---|---|
| Time saved | | | |
| Business result (revenue, retention, losses avoided) | | | |
| Less build and run cost | | | |
| **Net, payback** | | | |

Show sensitivity, and show the case **without** the least certain benefit. If it still pays back, it's a strong case.

## Pitfalls
- A technology shopping list before success criteria.
- One agent per department.
- The model writing SQL against raw tables.
- Demo-based sizing.
- A case that needs everything to go right.
