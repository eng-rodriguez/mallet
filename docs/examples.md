# Using Mallet

Open the project you want to work on and start a new Claude Code or Copilot chat. Ask in your own words. Mallet's skills may be selected by the client when relevant. In Claude Code you can also choose a skill explicitly with `/mallet:<skill>` followed by your request. Copilot's command picker and plugin support vary by client.

## Choose a task

| Command | Use it for | Example |
|---|---|---|
| `/mallet:delivery` | A medium or large application or DevSecOps feature | Implement the medicine lot recall search in this Jira ticket, following the existing API and UI patterns. For DevSecOps, add the requested security checks to the inventory service CI while preserving its existing deployment workflow. |
| `/mallet:small-change` | A bug fix or small feature | Fix the lot inventory calculation so reserved units are subtracted once. Run the relevant tests. |
| `/mallet:review` | Reviewing another developer's changes | Review this pull request's lot expiration checks. Report actionable findings with file and line references. |
| `/mallet:ticket` | Jira comments and closing notes | Draft a closing comment for the recall search using the changes and checks we verified. |
| `/mallet:investigate` | Teammate questions and investigations | Investigate why the inventory service rejects a lot, then draft a clear explanation for my teammate. |

Paste a ticket or describe the task after the command. You can also ask in your own words. Mallet uses technical guidance for security, platform, GitOps and the project stack when relevant. Use a Mermaid diagram when it makes an explanation easier to follow.

```mermaid
flowchart TD
    A[What do you need?] --> B[Medium or large feature]
    A --> C[Bug fix or small feature]
    A --> D[Review someone else's code]
    A --> E[Jira comment or closing note]
    A --> F[Question or investigation]
    B --> G["/mallet:delivery"]
    C --> H["/mallet:small-change"]
    D --> I["/mallet:review"]
    E --> J["/mallet:ticket"]
    F --> K["/mallet:investigate"]
```

## Choosing a model

Select a model in the client before starting work. Haiku suits bounded tasks such as summaries and focused searches. Sonnet suits ordinary implementation, debugging and reviews. Opus is available for particularly complex or high-impact work. Ask Mallet for a recommendation when needed. It does not switch the main chat's model. The client and account control selection and billing.

## Useful requests without commands

- “Find the cause of the failing medicine lot expiration test, fix it and run the relevant checks.”
- “Read this recall-tracking ticket and draft a short Jira update based on what is actually complete.”
- “Review the inventory service GitHub Actions workflow and identify excessive permissions.”
- “Inspect the inventory service Kubernetes deployment using the access I have, then explain the readiness failure.”
- “Prepare a conventional one-line commit for the lot traceability changes using my configured identity.”

Standing instructions guide model use and commit identity. Actual client settings, permissions and organization policies determine which instructions load and what the agent can do.
