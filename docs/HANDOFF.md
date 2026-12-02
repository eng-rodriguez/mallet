# Mallet implementation handoff

This handoff records the original plan. The owner authorized removal of the old local checkout on December 1, 2026. See [migration](migration.md) for current status.

## Objective and approvals

Build Mallet, a simple, reusable, cost-conscious software factory supporting GitHub Copilot app and VS Code, and Claude Code desktop and VS Code. The existing factory is at `/Users/josue/Developer/tmp/software-factory` and must be preserved as a reference until validation and explicit decommissioning authorization.

The user approved the existing repository assessment (Gate 1), target architecture and resource strategy (Gate 2), and the name `mallet` with display name Mallet. Gate 3 requires implementation validation and migration readiness approval. Gate 4 requires explicit authorization to decommission the old repository. Do not delete, archive or overwrite the existing factory without authorization.

## Status

Current validation and remaining blockers are recorded in [Gate 3 evidence](gate-3.md). The foundation status and original remaining-work list below capture the handoff scope.

The private GitHub repository is `eng-rodriguez/mallet`, local at `/Users/josue/Developer/repos/personal/mallet`. Initial commit `08007cc` contains a foundation, not a finished factory. Six shared skills and an installer were added. Three installer unit tests passed in the temporary source checkout. The existing factory's skills and templates were copied under `reference/`, with the MIT license retained. Their migration and integration still need review. No live-client compatibility, cost savings, performance or quality claims have been established.

## Approved design and user preferences

- A generic, principle-based core with task-specific capabilities, optional technology references, and environment and project profiles. Full Stack, DevSecOps and Platform overlap through shared capabilities rather than mandatory separate workflows.
- Everyday requests should work in natural language. Minimize required commands, context, unnecessary subagents and handoffs. Use deterministic tools for checks, selective independent agents for appropriate review and risk.
- Support pasted Jira tickets, accurate short progress and closing comments, code reviews, and Teams drafts. Communicate in a normal, concise, professional voice. Use evidence and avoid invented status. Do not send messages without explicit authorization.
- Choose the latest approved available model within an appropriate economical, standard or advanced tier. Use economical models for suitable routine work and escalate based on task complexity, evidence and risk. Provider and subscription billing vary. The professional monthly AI budget is $1,500. Personal subscriptions were stated as $100 Claude and $20 Codex. Native billing is authoritative; do not claim prompt guidance enforces a hard cap.
- Professional environment: macOS M3 Max, Docker Desktop, GitHub Actions, primary Nutanix NKP on-premises, Azure failover, Flux CD and possible future Argo CD. Azure uses token login; on-premises uses SSH tunnels and kubeconfigs. Agents have the user's authorized access, including read or write when needed. Distinguish read operations, mutations, runtime permissions and organizational rules. Do not implement blanket blocks that prevent legitimate read-only kubectl use.
- Personal environment: macOS M1 Pro, Colima and Docker, project-specific languages and stacks, GitHub Actions. Isolate work and personal identities, credentials, settings and knowledge.
- Use current official documentation and validate each client and version. Codex is a future provider consideration. Avoid forcing parity where clients differ.

## Remaining work

1. Inspect the current repository and initial implementation critically. Complete the architecture specification, separate ADRs, provider adapters, installation and update behavior, project/environment profiles, security and governance, and useful documentation.
2. Migrate applicable existing capabilities without duplicating unnecessary workflows. Review licensing, attribution, ownership, and organizational policy. Verify the copied reference files and links.
3. Implement deterministic validation, CI, meaningful tests and representative workflows. Exercise ticket intake, closing notes, code review, application, GitHub Actions, Kubernetes and GitOps, including permitted reads and denied operations.
4. Verify discovery and behavior in the Copilot app, Copilot VS Code extension, Claude Code desktop and Claude Code VS Code extension where available. Record actual client versions, gaps and blockers.
5. Establish comparable baseline and replacement evaluations for outcomes, review quality, agent/tool calls, tokens, cost and time where available. Clearly mark estimated or unavailable measures. Produce migration, rollback and decommissioning documentation.
6. Present evidence for Gate 3. Obtain separate Gate 4 authorization before decommissioning the existing factory.

The initial installer copies instructions and skill files and refuses conflicts. It does not set models, hooks, permissions, budgets, credentials, MCP or telemetry. Its compatibility and update strategy need further work. The README and docs state these limits. Continue implementation, do not present the foundation as complete.
