# Provider integration

| Surface | Repository instructions | Mallet skill location | Evidence |
|---|---|---|---|
| Copilot Chat in VS Code agent mode | `AGENTS.md` | `.github/skills` | User reported discovery and discount smoke test |
| GitHub Copilot app, local repository | App repository settings are documented. Verify whether the session picks up `AGENTS.md` before adding guidance there. | `.github/skills` | App session pending |
| GitHub Copilot CLI | `AGENTS.md` | `.github/skills` | Native skill listing passed |
| Claude Code in VS Code | `CLAUDE.md` | `.claude/skills` | User reported discovery and discount smoke test. Bundled engine listing passed separately. |
| Claude Desktop, local Code session | `CLAUDE.md` | `.claude/skills` | App installed. Code session pending. |
| Codex, local repository | `AGENTS.md` | `.agents/skills` | App-server skill listing passed. Authenticated client behavior pending. |

Sources for the paths and session setup are [GitHub agent skills](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/customize-cloud-agent/add-skills), [VS Code instructions](https://code.visualstudio.com/docs/agents/guides/customize-copilot-guide), [Copilot app customization](https://docs.github.com/en/copilot/how-tos/github-copilot-app/customize-github-copilot-app), [Claude Code skills](https://code.claude.com/docs/en/skills), [Claude Code desktop](https://code.claude.com/docs/en/desktop), [Codex skills](https://learn.chatgpt.com/docs/build-skills) and [Codex instructions](https://learn.chatgpt.com/docs/agent-configuration/agents-md).

## Plugin

The shared legacy plugin manifest and local marketplace expose five user-facing commands and additional task-specific guidance to Claude Code and Copilot. Isolated local marketplace registration and installation succeeded in Claude Code 2.1.332 and Copilot CLI 1.0.116. The Copilot CLI plugin loader listed nine skills and Claude's validator listed nine namespaced skills. Authenticated model behavior and VS Code plugin installation have not been observed. User configuration was not changed by these isolated checks.

Plugin skills load when selected or deemed relevant. They do not automatically inject `core/instructions.md`. The personal instruction installer writes dedicated Claude and Copilot files without changing existing instruction files. Claude reads unscoped rules at session startup. Copilot instructions with `applyTo: **` apply when matching files are in context; verify behavior for other requests and clients. Settings and managed policy can affect inclusion. Project-local instructions remain available via the project installer.

## Project-local install and discovery

Use the repository root, or the folder you will open for a synthetic local project. Install with `--provider copilot`, `--provider claude` or `--provider codex`. The default `both` installs Copilot and Claude. Start a fresh session rooted there. Keep installs project-local so managed policy and personal configuration can be checked independently.

- **Copilot VS Code:** Use Agent mode. In Chat Customizations or the slash picker, verify the names and origins of the skills. Check instruction references in a representative response.
- **Copilot App:** Open a local repository session and look under Customize → Skills. If repository instructions are absent, merge the shared guidance into the selected repository's Instructions setting after reviewing existing text. Check injection in a fresh session before treating this path as validated.
- **Claude VS Code and Desktop:** Open the same folder in a fresh Claude Code session. Desktop uses the Code tab and a local session. Check the slash picker and verify guidance with a representative task.
- **Codex:** The installer projects shared instructions to `AGENTS.md` and the skills to `.agents/skills`. Verify the skill picker or query `skills/list` on the local app server with the disposable repository as the working directory. An app-server listing exercises the loader without requiring an authenticated model turn.

Copilot can also discover the Claude and Codex skill directories. In the installed CLI build, the default mixed projection listed one copy of each skill from `.github/skills`. Scope and precedence can vary by client. Inspect skill origins and effective instructions when combining projections or existing customizations. Keep duplicate names and overlapping instructions under review.

## Model routing

For professional work, plan within the $1,500 monthly AI budget. Prefer an available, approved Haiku model for suitable bounded work and Sonnet for typical engineering. Use Opus when complexity, demonstrated difficulty or material risk warrants it. Select the latest approved available model within the appropriate tier, taking account of actual provider pricing and plan. Keep context focused, avoid unnecessary delegation and use deterministic checks. Record the resolved model and any fallback when evaluating usage.

Model routing is guidance. The client and account control model selection and billing, and the plugin does not automatically load the shared instructions for every request or enforce the budget. Use native usage and budget controls where available. Keep personal subscriptions and professional usage separate.
