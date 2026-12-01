# Case 04: HR policy assistant (fictional)

**Brief:** "We have 2,000 pages of HR policies across 12 countries. Employees keep emailing HR with the same questions. We want an assistant in Slack that answers policy questions. Budget is tight."

**Traps a strong answer catches:**
- Consider "no build" first: an off-the-shelf AI app with a connector to the policy repository may be enough.
- Answers must cite the specific policy and country, and say "I don't know" or escalate when they can't.
- Personal cases (an individual's leave or pay) should route to HR, not be answered by the assistant.
- Policies are stale knowledge, so the source of truth needs versioning and an owner.
- A cheap model tier plus retrieval probably suffices. Show the sizing.
- A baseline of email volume to HR gives the success measure.
