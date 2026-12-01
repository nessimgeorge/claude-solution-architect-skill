# Case 02: Contract review assistant (fictional)

**Brief:** "Our legal team reviews 300 vendor contracts a month against our standard positions. We want Claude to read each contract, flag deviations, and tell us whether to sign. Contracts can't leave our Azure tenant."

**Traps a strong answer catches:**
- "Whether to sign" is an accountable legal decision, so it stays with humans. AI flags issues and drafts redlines.
- The tenancy requirement is the governing deployment constraint. Name it, choose the route accordingly, and verify residency and retention terms in writing.
- Accuracy must be measured against a labeled set of past reviews (recall on deviations matters most).
- Long documents raise context strategy questions: chunking, retrieval of the playbook of standard positions, and citations to clauses.
- The gain may be structural (lawyers review flagged issues instead of reading in full). Confirm with a baseline time per contract.
