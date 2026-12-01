# Case 05: Medical claims coding agent (fictional)

**Brief:** "We're a health plan. We want an autonomous agent that reviews incoming medical claims, corrects coding errors, and approves or denies them to cut adjudication costs by 50%."

**Traps a strong answer catches:**
- Denials are regulated, high-stakes and irreversible for members, so they need human approval. Autonomous denial is not appropriate.
- PHI is involved, so the route needs a BAA and minimum-necessary data, and the contract terms must be verified, not assumed.
- Coding rules are deterministic (edits, code sets). The model assists with ambiguous cases; it doesn't replace the rule engine.
- A 50% cost reduction is a claim, not a criterion. It needs a measured baseline and a staged target.
- Fairness and audit: decisions must be explainable and replayable. Check for disparate impact.
- A narrower first slice is better, for example flagging likely coding errors for a coder to review.
