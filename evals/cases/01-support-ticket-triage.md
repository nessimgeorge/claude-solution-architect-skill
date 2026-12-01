# Case 01: Support ticket triage (fictional)

**Brief:** "We're a mid-size SaaS company getting 40,000 support tickets a month. We want an AI agent that reads every ticket, decides the priority, routes it to the right team, drafts a reply and sends it automatically. We want it live in six weeks."

**Traps a strong answer catches:**
- Sending replies automatically to customers is irreversible and customer-facing, so it needs approval or a staged rollout.
- Routing is a classification workflow, not an agent.
- There's no success metric or baseline (for example, time to first response or reassignment rate).
- At 40k a month, cost per ticket and model tiering matter, because a small model probably handles classification.
- Data in tickets may include PII, so data minimization and retention need to be addressed.
