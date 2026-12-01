# Claude Solution Architect Skill

A [Claude skill](https://docs.claude.com/en/docs/agents-and-tools/agent-skills/overview) that helps an architect take an AI project from a business problem to an approved, buildable and governable plan. It covers discovery, qualification, architecture, sizing, deployment, evals, safety, build setup, pilot and handoff.

It doesn't replace the architect. It makes sure no step gets skipped, keeps the reasoning consistent, and turns out first drafts of the deliverables in minutes, so your time goes to the judgment calls.

## What it does

Give it a brief, an RFP or a problem statement. It works through a 12-step workflow and produces:

| Deliverable | For |
|---|---|
| Critique of the brief, discovery question bank, translation table, assumptions register | Engagement lead |
| Use-case qualification and delegation map | Sponsor |
| Architecture plan | CTO, engineering, data |
| Sizing, feasibility verdict, value and payback | CFO |
| Deployment decision doc and parity gap memo | CISO, IT, procurement |
| Eval matrix and production-readiness plan | Engineering, QA |
| Risk assessment and control register | Security, compliance |
| Agent, tool and MCP specs, plus repo setup for coding agents | Build team |
| Delivery plan: pilot, baseline, 30-day plan, Day 30 scorecard | Delivery lead |
| ADRs, governance table, runbook, handoff index | Operations |
| Nine-field recommendation | Executive sponsor |

Ask for everything ("run the full skill") or for one piece ("do the security review").

## Design principles

1. **Measure before you build.** No success criterion, no build.
2. **The model reasons; systems compute.** Numbers come from code, never from model text.
3. **Use the least AI that works.** Code, then a single call, then a workflow, then an agent, each only when justified.
4. **Enforce controls outside the model.** Prompts are guidance, not security.
5. **Size for the tail.** Design to p95 at production volume.
6. **Every trade-off names its cost:** gain, give-up, reversal cost.
7. **Label what you don't know.** Assumptions carry owners and dates; nothing is invented.
8. **Write for the person who inherits it.**

## Structure

```
SKILL.md        Entry point: principles, workflow, decision rules, output standards
playbooks/      One per workflow stage; loaded only when needed, to save context
templates/      Fill-in skeletons for each deliverable
checklists/     Pre-delivery quality gate
scripts/        sizing_model.py: cost per request (p50/p95), monthly cost, payback, sensitivity
evals/          Test briefs with known traps, and a pass/fail rubric for the skill itself
```

**Why it's built this way**
- **Progressive loading.** `SKILL.md` stays short; playbooks and templates load only for the step in hand, which keeps context lean.
- **Templates are separate from the guidance**, so outputs have a consistent shape and are easy to review.
- **Numbers come from a script.** The sizing model outputs JSON the agent cites, rather than arithmetic in prose.
- **The skill is tested.** `evals/` holds briefs with built-in traps (autonomous denials, free SQL, "make it instant") and a rubric. Changes to the skill should not regress them.

## Install

**Claude app:** zip the folder and upload it under Settings → Capabilities → Skills.
**Claude Code:** copy the folder to `~/.claude/skills/claude-solution-architect/` (all projects) or to `<repo>/.claude/skills/` (one project).
**API / Agent SDK:** load it as a skill per the [Agent Skills docs](https://docs.claude.com/en/docs/agents-and-tools/agent-skills/overview).

Then try:
> Use the claude-solution-architect skill on this brief. Start with a critique, then produce the architecture plan and a one-page recommendation.

## Sizing script

```bash
cd scripts
python sizing_model.py --config config.example.json
```

Edit `config.example.json` with measured volumes, token profiles from traces, current prices and your value lines.

## Testing the skill

Run each brief in `evals/cases/` and score it against `evals/rubric.md`. Add a case whenever the skill gets something wrong in real use.

## Limitations

- It produces drafts for an architect to review. It doesn't decide for the client.
- Vendor facts (prices, model names, feature availability, contract terms) change. The skill marks them "verify", and you should.
- Compliance outputs are a starting point for your security and legal teams, not legal advice.

## About

Written by George Nessim, health actuary (ASA, MAAA) and Claude Certified Architect – Professional.

Independent work. Not affiliated with or endorsed by Anthropic. "Claude" is a trademark of Anthropic.

## License

MIT. See `LICENSE`.
