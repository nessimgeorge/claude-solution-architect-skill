# Runbook: [system]

| Symptom | Likely cause in the architecture | First action | Escalate to |
|---|---|---|---|
| Accuracy drifts down slowly | Data drift or a stale eval set | Compare dataset versions; check data tests | |
| Sudden accuracy drop | Model or prompt change | Check version tags on runs; roll back | |
| Latency spike | Slow tool, or provider overload | Check tool timings in traces; circuit breaker state | |
| Intermittent tool failures | Server restarts or policy timeouts | Check server health and policy decision logs | |
| Cost rise | Longer loops, cache misses, changed prompt prefix | Check cache hit rate and tool calls per request | |
| "Numbers don't match" | Metric definition drift, or a stale build | Compare metric versions; rebuild. **Never patch it in a prompt** | |

**Escalation path:** champion → product owner → platform on-call → architect → vendor support

Every new incident adds a row here **and** an eval case.
