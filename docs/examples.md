# Using Mallet

Open the project you want to work on and start a new Claude Code or Copilot chat. Ask in your own words. Mallet's skills may be selected by the client when relevant. In Claude Code you can also choose a skill explicitly with `/mallet:<skill>` followed by your request. Copilot's command picker and plugin support vary by client.

## Everyday work

| Skill | Example request |
|---|---|
| `/mallet:engineering` | Fix the inventory calculation so units reserved for an order are subtracted once from the available quantity for each medicine lot. Add the relevant tests and run the project's checks. |
| `/mallet:delivery` | Implement the medicine lot search described in this ticket. Follow the existing API and UI patterns and verify the change. |
| `/mallet:review` | Review my changes to the medicine lot expiration checks for correctness, security issues and missing tests. Give me findings with file and line references. |
| `/mallet:ticket` | Here is a Jira ticket for a medicine lot recall search. Identify its acceptance criteria, implement the change and draft a short progress comment based on what you verified. |
| `/mallet:closing-notes` | Draft closing notes for the medicine lot recall search for the product team. Include the actual checks and any outstanding work. |
| `/mallet:pr-format` | Draft a pull request title and description for the lot traceability changes using this repository's template. Include the checks I ran. |
| `/mallet:security` | Review this change to access permissions for medicine inventory and lot records. Identify authorization gaps and actionable security issues. |
| `/mallet:platform` | Diagnose why the inventory service container cannot write to its data directory. Preserve non-root execution and run available local checks. |
| `/mallet:gitops` | Prepare a production promotion of the inventory service staging image digest. Preserve the existing Flux delivery owner and explain the recovery path. |
| `/mallet:model-selection` | Recommend Haiku, Sonnet or Opus for investigating a medicine lot reconciliation issue and briefly explain why. |

For example, type `/mallet:review Review my medicine lot expiration changes`. For a Jira ticket, paste the ticket after your request. Check generated Jira, Teams and pull request drafts before posting.

## Choosing a model

Select a model in the client before starting work. Haiku suits bounded tasks such as summaries and focused searches. Sonnet suits ordinary implementation, debugging and reviews. Opus is available for particularly complex or high-impact work. The model-selection skill gives a recommendation; it does not switch the main chat's model. The client and account control selection and billing.

## Useful requests without commands

- “Find the cause of the failing medicine lot expiration test, fix it and run the relevant checks.”
- “Read this recall-tracking ticket and draft a short Jira update based on what is actually complete.”
- “Review the inventory service GitHub Actions workflow and identify excessive permissions.”
- “Inspect the inventory service Kubernetes deployment using the access I have, then explain the readiness failure.”
- “Prepare a conventional one-line commit for the lot traceability changes using my configured identity.”

Standing instructions guide model use and commit identity. Actual client settings, permissions and organization policies determine which instructions load and what the agent can do.
