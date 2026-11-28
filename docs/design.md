# Design and migration

Mallet keeps shared principles and task skills in `core/`. The installer copies them to client-native locations. These are snapshots; changes to Mallet require deliberate reinstallation or manual merging. Existing project instructions require manual integration. Installation does not configure permissions, models, hooks, credentials, MCP servers, telemetry or spending limits.

The project profile is optional and may be referenced by project instructions. Professional and personal profiles belong in their respective environments. Do not commit secrets or proprietary project knowledge to the shared factory. Review copied material and organization policy before distribution.

Select the latest approved available model for each capability tier in the client. Start with an economical model for straightforward tasks, use a capable engineering model for implementation and reviews, and escalate for material risk, ambiguity or repeated verified failure. Verify model availability and resolved versions per client. A prompt cannot enforce this selection.

For professional use, account for subscriptions and any other in-scope costs within the $1,500 monthly ceiling. Configure provider budgets and hard stops where authorized and available. For personal use, account for the user's Claude and Codex subscriptions and additional usage separately. Use provider billing reports for actual charges; task-level estimates may be unavailable. This repository does not enforce budgets or collect telemetry.

The existing factory's detailed skills and release templates remain under `reference/` for migration and review, not automatic execution. Before adopting a template, inspect its triggers, permissions, credentials, actions, deployment ownership, approval configuration and recovery process. Preserve the original repository until the replacement is validated and accepted.

## Validation and acceptance

Unit tests cover installation and conflict handling. Test Copilot app, Copilot VS Code, Claude desktop and Claude VS Code separately for discovery, model selection and skill behavior. Run representative application, CI security, Kubernetes/GitOps, review, ticket and denied-operation cases. Compare task outcomes and available usage data with the old factory. No live client results, savings, compatibility or quality improvement are claimed by these files.

## Decision record

- Shared skills and provider-native installation reduce divergence, at the cost of explicit updates to installed snapshots.
- Direct work and selective delegation reduce prescribed handoffs; independent review is selected for material risk.
- Runtime permissions, sandbox, service access and organization policy enforce boundaries. No regex shell guard is installed. Authorized read-only Kubernetes and cloud commands remain subject to those controls.
- Model routing and budget policy are guidance until supported provider controls enforce them.
