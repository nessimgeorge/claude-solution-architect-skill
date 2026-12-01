# Playbook 04: Evals and production readiness

**Goal:** agree what "good" means as automated tests before production code exists, and build in reliability and visibility from the start.

## 1. Every success measure becomes a test

Fill in `templates/eval-matrix.md`. Areas to cover:
- accuracy;
- grounding (every figure and claim traces back to a source);
- saying "I don't know" when it should;
- privacy and safety;
- security (access leakage, injected instructions);
- speed;
- cost;
- usefulness as rated by real users.

**Scoring methods:**
1. **Code checks:** exact matches, schema validation, comparing numbers in the answer against tool outputs. Use these first; they're cheap and consistent.
2. **Model-graded:** for judgment calls, using a different model or prompt from the one under test, a written rubric, and a fixed set of verdicts. **Compare against human scores** before relying on it.
3. **Human review:** small, regular samples.

## 2. Test data

- Start with 20–50 realistic cases. Add edge cases and adversarial ones.
- Keep a **tuning set** and a separate **release set**, and refresh the release set over time.
- Where correct answers are hard to come by, create them by building data with **known answers and decoys**.
- Turn every production incident into a test.
- For multi-step agents, score the whole run, not just the final answer.

## 3. Release rules

- Tests run automatically on any change to prompts, tools, models or data definitions.
- A change ships only if nothing drops below its agreed tolerance.
- Swapping the model version counts as a full release.

## 4. Reliability

| Where | Practice |
|---|---|
| API calls | Retries with backoff and jitter on rate-limit and server errors |
| Dependencies | Circuit breakers and a useful non-AI fallback |
| Orchestration | A cheaper or smaller model on timeout; a failed helper agent is retried, skipped with a note, or escalated |
| Parallel work | Confirm every dispatched task returned, or flag what's missing |
| Agent loops | Limits on steps, time and spend; stop on the API signal |
| Versions | Pinned, with a documented upgrade procedure |

## 5. Visibility

- **One trace ID** follows a request through the UI, API, agent, tools and permission checks.
- **Track** test scores, latency, cost, tool errors and refusals.
- **Alert** on unusual movement.
- **Tag every run** with model, prompt, tool and data versions, so changes can be blamed accurately.

When something breaks, work out where before fixing it: the data, retrieval, the prompt, the model, a tool, or the orchestration.

Report technical metrics in business terms, for example wait time instead of latency, or how often an answer can be trusted instead of accuracy.

## 6. Experiments after launch

Write down the hypothesis and the main metric first, and check the sample size you'll need. At low volume, **replay past traffic** rather than running a live A/B test for months.

## Pitfalls
- Leaving testing to user acceptance.
- Trusting an uncalibrated model grader.
- Tuning on the release set.
- Dashboards nobody owns.
