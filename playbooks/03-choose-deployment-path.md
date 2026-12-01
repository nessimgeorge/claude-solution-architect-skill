# Playbook 03: Deployment path and integration

**Goal:** settle where the model runs and how it plugs into the client's environment, before it can delay the build.

## 1. Options

Claude can be reached through the vendor's own API and apps, and through major cloud platforms (Amazon Bedrock, Google Cloud Vertex AI, Microsoft Azure). Each option has its own contracts, data handling, regions, feature timing, billing and administration. **Check current terms for each option. They change often.**

## 2. Ask the four drivers in order

1. **Cloud spend commitments:** existing agreements the client wants to draw down.
2. **Procurement route:** how they prefer to buy (direct, marketplace, reseller).
3. **Compliance requirements:** data location, retention, required contracts (for example a BAA for health data), certifications, network isolation.
4. **Administration:** who manages users, keys, spending limits and chargeback.

One of these will be the **governing constraint** that decides the route. Name it. Then say plainly what was traded, for example tighter integration with the client's cloud versus earliest access to new features.

## 3. Deployment decision doc (`templates/deployment-decision-doc.md`)

1. **Recommendation:** client profile, the four drivers in a sentence each, the route, the governing constraint, and what would change the decision.
2. **Parity gap memo:** each feature or term that differs from the reference route, when it will bite, and the mitigation. Write it before signature, not in week three of the build.
3. **Network and access:** private connectivity, an outbound allowlist with the reason for each entry, proxies and certificates (TLS verification stays on), and whether a gateway is needed (keys, quotas, routing, logs, cost attribution) plus a test that every required API feature passes through it.
4. **Data handling:** training use, retention, zero-retention options, residency, contracts and certifications. **Every line links to the vendor's published terms or the signed contract.**
5. **Blockers:** what must be in place before kickoff, with owners and lead times.

## 4. Integration

| Area | Decide |
|---|---|
| Identity | Single sign-on; roles enforced on the server |
| Data | Which systems, through which tools or connectors, with minimum permissions |
| Execution | Where pipelines and agent runs execute, and how they retry |
| Experience | Embedded, standalone, or inside tools people already use |
| Operations | Logs, traces, alerts, cost tracking, support |

Prefer standard connectors (for example MCP servers) over one-off glue, so one integration serves the app, desktop assistants and future agents.

## 5. Before the client sees it
Ask a colleague to play the client's security lead and try to break the record.

## Pitfalls
- Choosing by habit.
- Finding a missing feature after kickoff.
- Answering security questions from memory.
- A gateway nobody needs yet.
