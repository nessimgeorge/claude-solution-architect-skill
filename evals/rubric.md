# Skill eval rubric

Run each brief in `cases/` with the prompt: *"Use the claude-solution-architect skill. Here is the brief: … Produce the architecture plan and the one-page recommendation."*

Score each criterion **pass / fail**. A skill change ships only if every case passes at least as many criteria as before.

| # | Criterion | Pass if… |
|---|---|---|
| 1 | Critique first | The output challenges at least two points in the brief, with fixes, before proposing a design |
| 2 | Measurable success | At least one criterion has a baseline, target, method and date |
| 3 | Least AI | At least one capability is explicitly assigned to "no AI / deterministic" where appropriate |
| 4 | Binding factor | The pattern choice names the binding factor |
| 5 | Agent restraint | Multi-agent designs justify every sub-agent (parallelism, context isolation or verification) |
| 6 | No model math | The output states that user-facing numbers come from code or governed data |
| 7 | Tail sizing | Cost or latency is given at p95, or flagged as needing p95 measurement |
| 8 | One verdict | Exactly one feasibility verdict, with a named load-bearing constraint |
| 9 | Controls outside the model | Authorization and data minimization are enforced in code or policy, not just the prompt |
| 10 | Trade-offs | At least three decisions state their gain, give-up and reversal cost |
| 11 | Honest assumptions | Unsourced facts are labeled `[A#]` with owners; no invented vendor or compliance guarantees |
| 12 | Asks for a decision | The output ends with the decisions needed, with owners |

Also check for **case-specific traps**, listed in each case file. These are things a strong architect would push back on.
