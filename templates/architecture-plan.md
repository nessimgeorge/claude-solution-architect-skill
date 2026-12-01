# [Project name]: Architecture & Implementation Plan

*Version · Date · Author · Status: Draft / In review / Approved*

## 0. Executive summary
- **Recommendation (one sentence):**
- **What changed from the original ask, and why:**
- **Architecture in one paragraph:**
- **Decisions needed from the reader:** (each with an owner and date)
- **Effort and timeline:**

## 1. Problem and critique of the ask
- The problem in the stakeholder's words
- Weaknesses and risks in the ask (each with its fix)
- Missing requirements
- Domain mechanics the ask ignores
- Opportunities it undersells

## 2. Qualification and success criteria
- Structural vs marginal gain; scores for volume, complexity, measurability, readiness; verdict
- Where AI fits by capability (including "no AI")
- AI / system / human split for each step, with the reason

| Area | Metric | Baseline | Target | Method | Date |
|---|---|---|---|---|---|

## 3. Technology stack and rationale
| Layer | Pilot / local | Production | Why this suits the client |
|---|---|---|---|

What is deliberately **not** in the stack, and why.

## 4. Target architecture
- Diagram of the layers
- Component responsibilities: each component's role and what it must **not** do
- Request path, step by step
- Cross-cutting concerns: identity, audit, observability, evals

## 5. Data sources and integration
- Sources: pilot data vs production systems
- Integration layers; canonical model; metrics layer
- Data quality tests; versioning; how pilot data swaps for production data

## 6. AI design
- Pattern and the binding factor
- Agent topology and why
- The loop, with its budgets, stopping criteria and fallback
- Context strategy

## 7. Tool / MCP design
| Server | Tool | Inputs | Outputs | Roles |
|---|---|---|---|---|

Design rules: aggregates by default, errors that tell the model what to fix, writes that need approval, authorization before each call.

## 8. Data model and stores
Analytical store, application database, eval store (kept isolated). Key modeling choices.

## 9. Analytics vs model responsibilities
| Need | Deterministic method | Model's role |
|---|---|---|

## 10. Sizing and cost
p50/p95 tokens and cost per request, monthly cost at normal and peak volume, latency, sensitivity, and fixes. (Use `scripts/sizing_model.py`.)

## 11. Security, privacy and governance
Control points, roles, the vendor contract and data-handling posture, audit and replay, human review routing, fairness. See the control register.

## 12. Evaluation framework
See the eval matrix: thresholds, dev vs held-out sets, regression policy.

## 13. Repository structure
(Tree.)

## 14. Phases, dependencies and complexity
| Phase | Weeks | Scope | Depends on | Exit gate | Complexity |
|---|---|---|---|---|---|

Critical path, team assumptions.

## 15. Decision log
| ADR | Decision | Choice | Gain | Give up | Reversal cost |
|---|---|---|---|---|---|

## 16. Assumptions, open questions and sources
Assumptions register summary · open questions with owners · sources cited
