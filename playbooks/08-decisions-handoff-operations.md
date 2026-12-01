# Playbook 08: Decisions, handoff and operations

**Goal:** every significant decision is recorded, and the client can run and change the system without you.

## 1. Present trade-offs so stakeholders can act

For each significant decision, answer:
- **Gain:** what do we get?
- **Give up:** what do we accept or postpone?
- **Reversal cost:** what happens if we must reverse it later? (The question most often skipped.)
- **Compliance posture** (regulated work): what does it change?

Offer two or three real options, and recommend one with the reason.

## 2. ADRs (`templates/adr.md`)

Write an ADR for any decision that's expensive to reverse, affects several teams, or would puzzle a newcomer. Each records:
- the situation;
- the options, including the rejected ones;
- the choice;
- the consequences;
- the owner;
- the evidence;
- the status.

**Common ADRs for AI systems:**
- hosting option;
- model choice and tiering;
- single vs multi-agent design;
- data model and metric definitions;
- how the AI accesses data;
- what needs human approval;
- retention;
- the test and release policy.

## 3. Governance table

Monitoring is not a feedback loop. A signal only matters if it moves through signals → triage → decide → act → review, with an owner at each step. Use `templates/governance-table.md`. For each alert, record:
- the signal;
- the threshold, tied to a requirement;
- what triggers action;
- what action;
- who acts;
- the review schedule.

If a signal wouldn't change anyone's decision, drop it.

Also agree:
- **Service levels:** availability, response time, what counts as a breach, and the response to one.
- **A cost estimate** before the first bill arrives.

## 4. Runbook (`templates/runbook.md`)

Write it as symptom → probable cause → first step → who to escalate to. Every new incident adds a runbook entry **and** a test. Find the real cause: "switch models" isn't a diagnosis, and wrong numbers are fixed in the metric definitions, never in a prompt.

## 5. Handoff package

| Document | Engineers | Auditors | Future architects | Location |
|---|---|---|---|---|
| Architecture plan and ADRs | ✓ | ✓ | ✓ | |
| Metric definitions and data dictionary | ✓ | ✓ | | |
| Control map and security answers | | ✓ | ✓ | |
| Model documentation | ✓ | ✓ | | |
| Runbook | ✓ | | ✓ | |
| Test results by release | ✓ | ✓ | ✓ | |

**Test the package:** could a competent architect who wasn't in the room make a safe change using only these documents?

## 6. Results record
After the pilot, record:
- the scope;
- the main metric before and after;
- the controls in place;
- who owns ongoing measurement;
- where else it could be reused.

Expansion decisions should rest on this record.

## Pitfalls
- Decisions that only exist in chat threads.
- Alerts nobody owns.
- Handing over a slide deck.
- Prompt edits to fix data problems.
