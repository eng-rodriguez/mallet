# Using Mallet

Open the project you want to work on and start a new Claude Code or Copilot chat. Ask in your own words. Mallet's skills may be selected by the client when relevant. In Claude Code you can also choose a skill explicitly with `/mallet:<skill>` followed by your request. Copilot's command picker and plugin support vary by client.

## Everyday work

| Skill | Example request |
|---|---|
| `/mallet:engineering` | Fix the discount calculation so the discount is applied once per order. Add the relevant tests and run the project's checks. |
| `/mallet:delivery` | Implement the customer search feature described in this ticket. Follow the existing API and UI patterns and verify the change. |
| `/mallet:review` | Review my current changes for correctness, security issues and missing tests. Give me findings with file and line references. |
| `/mallet:ticket` | Here is a Jira ticket. Identify its acceptance criteria, implement the change and draft a short progress comment based on what you verified. |
| `/mallet:closing-notes` | Draft closing notes for this change for the product team. Include the actual checks and any outstanding work. |
| `/mallet:pr-format` | Draft a pull request title and description using this repository's template. Include the checks I ran. |
| `/mallet:security` | Review this authentication change for authorization gaps and actionable security issues. |
| `/mallet:platform` | Diagnose why this container cannot write to its data directory. Preserve non-root execution and run available local checks. |
| `/mallet:gitops` | Prepare a production promotion of the staging image digest. Preserve the existing Flux delivery owner and explain the recovery path. |
| `/mallet:model-selection` | Recommend Haiku, Sonnet or Opus for this task and briefly explain why. |

For example, type `/mallet:review Review my current changes`. For a Jira ticket, paste the ticket after your request. Check generated Jira, Teams and pull request drafts before posting.

## Choosing a model

Select a model in the client before starting work. Haiku suits bounded tasks such as summaries and focused searches. Sonnet suits ordinary implementation, debugging and reviews. Opus is available for particularly complex or high-impact work. The model-selection skill gives a recommendation; it does not switch the main chat's model. The client and account control selection and billing.

## Useful requests without commands

- “Find the cause of the failing test, fix it and run the relevant checks.”
- “Read this ticket and draft a short Jira update based on what is actually complete.”
- “Review this GitHub Actions workflow and identify excessive permissions.”
- “Inspect the Kubernetes deployment using the access I have, then explain the readiness failure.”
- “Prepare a conventional one-line commit using my configured identity.”

Standing instructions guide model use and commit identity. Actual client settings, permissions and organization policies determine which instructions load and what the agent can do.
