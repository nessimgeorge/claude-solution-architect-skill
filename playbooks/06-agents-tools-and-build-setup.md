# Playbook 06: Agents, tools, MCP and build setup

**Goal:** a spec precise enough that engineers and coding agents can start immediately, with guardrails already in place.

## 1. Agent loop

- The loop continues while the API reports a tool request. Every request gets exactly one result.
- It ends on the API's stop signal, backed by limits on steps, time and tokens.
- **Dependent steps** use a persistent session; **independent tasks** use separate calls.
- **Helper agents** get a complete, standalone brief and return structured results: findings, sources, coverage and blockers.
- **Errors** say what was attempted, what failed, any partial results and possible next steps. A permission failure must never look like "no results".
- Limit how many helpers run in parallel, because cost grows with each one.

## 2. Tools

- **Keep each agent's toolset small** (roughly 4–8 tools) and relevant to its role.
- **Write descriptions as documentation:** purpose, when to prefer this tool over similar ones, the input format with an example, limits and edge cases.
- **Use typed schemas** with enums where values are fixed. Allow empty fields so the model never has to invent a value.
- **Return errors the model can act on:** a category and whether retrying will help.
- **Reads are safe to repeat; writes wait for approval.**
- **Check permissions before execution**, and log the check.

## 3. MCP servers

- **Tools** are called by the model, **resources** are supplied by the app, and **prompts** are chosen by the user.
- **Split servers along trust boundaries**, for example internal metrics versus external content.
- **Transport:** HTTP for shared services, stdio for local single-user tools. Test on the transport you'll deploy.
- **No secrets in project config.** Use environment variables, and enforce access on the server.
- **Reuse.** One server can serve the app, analysts' desktop assistants and coding agents.

## 4. Repo setup for coding agents (for example Claude Code)

| Mechanism | Purpose | Example |
|---|---|---|
| Project memory file (for example `CLAUDE.md`) | Conventions, commands, and the reasons behind the rules | "Figures come from tools, never from prompts" |
| Folder-specific rules | Conventions for one area of the repo | Style rules for the data models folder |
| Skills | Multi-step procedures the team repeats | "Add a new metric", "add a test scenario" |
| **Hooks** | Things that must always or never happen | Block access to test answer keys and secrets; run tests before finishing |
| Org-managed settings | Policies individuals can't override | Approved servers, blocked paths, sandboxing |
| Reviewer agent | A fresh, read-only second opinion | Reviews each diff against the review checklist |

**Where a rule goes:**
- Explained it twice → make it a **skill**.
- Corrected the same mistake twice → add it to **CLAUDE.md**.
- It must always (or never) happen → make it a **hook** or **managed setting**.

**Way of working:**
- Read and plan before editing. Use planning mode for changes across several files.
- Keep requirements, design and plan as separate short documents.
- Review each pull request against a checklist, and require a human to approve merges into production branches.
- Run the eval suite whenever the agent's instructions, skills or hooks change.

## 5. Output
- Agent and helper specs: tools, limits, output format.
- Tool schemas.
- MCP server list.
- Starter repo files.

## Pitfalls
- Huge toolsets.
- One-line tool descriptions.
- Secrets in config.
- Hard rules that exist only as instructions.
