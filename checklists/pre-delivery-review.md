# Pre-delivery review (run before anything reaches a stakeholder)

**Discovery and qualification**
- [ ] Every requirement traces to a stakeholder statement or a labeled assumption with an owner and date
- [ ] "No AI" was considered for each capability
- [ ] Each step is assigned to the model, systems or people, with a reason
- [ ] The use case passes the measurability gate; readiness risks are named

**Design**
- [ ] The pattern is justified by a named binding factor
- [ ] Agents and sub-agents are justified; the loop has budgets, stop criteria and a fallback
- [ ] No number shown to users is produced by model text
- [ ] Live state is reached through tools, not retrieval or free SQL
- [ ] Each step has a model tier, an eval gate and a rollback criterion

**Sizing and value**
- [ ] Cost and latency are modeled at production volume and at p95, with a sensitivity table
- [ ] There is exactly one feasibility verdict, with its load-bearing constraint
- [ ] The business case is shown without its most uncertain benefit

**Deployment, security and governance**
- [ ] The governing constraint is named, and the route satisfies it
- [ ] The parity gap memo is written, with mitigations
- [ ] Identity is verified server-side; tools have least privilege; logging is in place
- [ ] Every entry point has been risk-assessed, including indirect injection; gates fail closed
- [ ] Human review matches impact and reversibility
- [ ] Every obligation has a control, an owner and live evidence
- [ ] No compliance or vendor claim is made without a written source

**Delivery and operations**
- [ ] The eval suite exists before production code
- [ ] The baseline is captured or scheduled before kickoff; success criteria use the standard format
- [ ] The governance table and SLA exist before launch
- [ ] Every trade-off states its gain, give-up and reversal cost
- [ ] Documentation passes the test "could a competent architect who wasn't in the room make a safe change?"
- [ ] Facts that go stale (prices, model names, feature availability) are marked "verify"
- [ ] The document ends with the decision needed from the reader
