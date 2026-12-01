# Playbook 05: Safety, security and governance

**Goal:** a system that stays safe even when the model gets something wrong.

## 1. Defense in depth

Don't rely on any single layer:
- **The model's built-in behavior.** Useful, but it knows nothing about your domain's rules.
- **Instructions.** Scope, rules and output format.
- **Runtime checks.** On user input, on anything retrieved or returned by tools, and on outputs.
- **Enforced permissions.** Who can call which tool on which data, checked in code before anything happens.

If a rule must hold, it belongs in the last two layers. Instructions alone are not a control.

## 2. Risk assessment

Walk every entry point: user input, retrieved content, tool outputs, model output and logs. Assess each against the risk categories below (they map onto the [OWASP Top 10 for LLM Applications](https://owasp.org/www-project-top-10-for-large-language-model-applications/)):

| Category | Example | Typical control |
|---|---|---|
| R1 Direct prompt injection | A user tries to override the rules | Input checks; permissions enforced outside the model |
| R2 **Indirect** prompt injection | Instructions hidden in a retrieved page or document | Treat retrieved content as data; screen it; allowlist sources |
| R4 Tool and action abuse | Tools that can do more than the task needs | Least-privilege tools; writes go to an approval queue |
| R5 Data exposure | PII or PHI in outputs, logs or traces | Aggregate-level tools, suppression of small groups, output scanning, redacted logs |
| R3 Token-budget exhaustion | Runaway loops, oversized queries | Budgets, rate limits, row caps |
| R6 Over-reliance | Users trusting confident errors | Citations, confidence labels, stated blind spots, approvals |

Record each risk in `templates/control-register.md`: likelihood, impact, control, owner and evidence.

## 3. The guarded path

Check input → model → check output (sensitive data, grounding, policy) → **permission check before any action** → respond.

Every check blocks when in doubt and logs when it blocks. Enforce the order of steps in code (check before showing, approve before executing), not in instructions.

## 4. When a person must review

Match human review to impact and reversibility:

| | Easy to undo | Hard to undo |
|---|---|---|
| **Low impact** | Automate; audit a sample | Automate with an approval for exceptions |
| **High impact** | Review before acting when the model is unsure | **Always** a named approver, plus a compliance check where regulated |

Give reviewers the inputs, the output and the reason it was flagged. Approve at the plan level where possible, so reviewers don't tune out.

## 5. Fairness

Test results across relevant subgroups, and instrument the four injection points where unequal outcomes enter: the retrieval corpus, prompt framing, few-shot examples, and downstream routing. Keep decision logs that let someone reconstruct why an outcome happened.

## 6. Compliance mapping

For each obligation (privacy law, sector rules, contracts, model-risk policy, internal audit):

| Obligation | Control | Owner | Evidence (a log or test result, not a policy PDF) | How often re-checked |
|---|---|---|---|---|

A compliant route is a prerequisite, not proof: how you configure and use it matters too. "Not used for training" and "not stored" are different promises, so confirm each one separately against the vendor's published terms.

## 7. Security questionnaire

Pre-fill the client's security questionnaire:
- hosting option;
- what data reaches the model;
- training use and retention;
- identity;
- permissions;
- logging;
- certifications;
- controls on desktop and IDE AI tools.

Mark each answer ready or pending, with an owner.

## Pitfalls
- "The prompt tells it not to."
- Forgetting retrieved content is an attack surface.
- Approvals on everything, or on nothing.
- Evidence that's just a policy document.
