# Legacy hooks and agents

The old factory at revision `213a90f804a8395a747e8e894959c0bc573f2baf` contains the following components. This is a review for the owner. Mallet does not install them.

| Legacy hook | What it does | Adoption consideration |
|---|---|---|
| Shell guard | Blocks selected Terraform, Kubernetes, Helm, Azure, AWS, Git and local shell patterns; optionally scans staged files with gitleaks. | Regex is not a shell parser. It blocks some authorized read-only production-context commands and legitimate authorized mutations. Use client permissions and service authorization as the boundary. Adopt a targeted secret scan only if it fits the project's existing checks. |
| File guard | Blocks sensitive-looking files, Terraform lockfiles and edits to migrations found on the remote default branch. | May prevent legitimate configuration, dependency and migration work, and requires a local remote-tracking branch. Prefer project-specific checks and existing access controls. |
| Formatter | Runs Ruff, local Prettier or Terraform fmt after edits. Failures do not block the turn. | Can change files without an explicit request and may conflict with project formatters. Consider an opt-in project-native command. |
| Stop quality gate | Runs configured checks or stack-specific defaults after changes and blocks stopping once on failure. | Can be slow, execute project commands or cover only selected stacks. Prefer agent-selected project checks and report failures; an opt-in gate needs an agreed scope and commands. |

| Legacy agents | Model declared | Role and adoption consideration |
|---|---|---|
| codebase-researcher | Haiku | Focused discovery. A low-cost read-only researcher could help on large tasks; ordinary work may be cheaper without delegation. |
| architect, security-reviewer | Opus | Architecture and independent security review. Consider for material risk or demonstrated complexity rather than every task. |
| application-builder, django-builder, react-builder, infra-builder, pipeline-builder, ai-engineer | Sonnet | Stack-specific implementation. Mallet now carries focused references for the common stacks; adopt agents only where independent delegation helps. |
| design-reviewer, implementation-validator, pr-reviewer, test-verifier | Sonnet | Independent design, implementation, PR and test review. Consider one reviewer selected by risk rather than a fixed chain. |
| story-writer | Sonnet | Writes briefs and stories. The ticket skill covers a concise path; a separate agent may help for large planning work. |

These are declared defaults, not proof of the actual model or cost in prior sessions. Claude Code allows a subagent model alias, subject to per-invocation overrides, account availability and policy. Copilot custom agent capabilities and model IDs vary by surface. Starting a subagent adds calls and context, so model-assigned agents do not automatically reduce total cost.

Mallet now contains model-selection guidance and a standalone model-selection skill. The selected main conversation model remains controlled by the client. Forcing a subagent for every task would add delegation and is not implemented. Client-side model choices and actual native usage remain authoritative.

Sources: [Claude subagents](https://code.claude.com/docs/en/sub-agents), [Copilot custom agents](https://docs.github.com/en/copilot/concepts/agents/coding-agent/about-custom-agents), [Claude hooks](https://code.claude.com/docs/en/hooks), [Copilot hooks](https://docs.github.com/en/copilot/reference/hooks-reference).
