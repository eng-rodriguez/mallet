# Mallet architecture

Mallet is a provider-neutral instruction and skill package. It has no hosted service, credential store or mandatory agent framework.

## Components

- `.claude-plugin/plugin.json`: shared Claude Code and Copilot legacy plugin manifest exposing the skills.
- `core/instructions.md`: universal working behavior.
- `core/skills/*/SKILL.md`: bounded task capabilities.
- `scripts/install.py`: provider-native project projection and safe update behavior.
- `scripts/install-user-instructions.py`: separate personal instruction files for Claude and Copilot.
- `examples/project.md`: non-secret project profile template.
- `reference/`: read-only migration source from the existing factory.
- `evals/`: deterministic representative workflows and evidence.

## Provider projections

| Provider | Shared instruction | Skills |
|---|---|---|
| GitHub Copilot CLI / VS Code | `AGENTS.md` | `.github/skills/<skill>/SKILL.md` |
| Claude Code desktop / VS Code | `CLAUDE.md` | `.claude/skills/<skill>/SKILL.md` |
| Codex / local | `AGENTS.md` | `.agents/skills/<skill>/SKILL.md` |

The projections are intentionally snapshots. A manifest in `.mallet/install.json` records ownership and source hashes. Normal installation refuses existing files. `--update` changes only unchanged installed files and refuses unmanaged, deleted or locally modified targets. See [provider integration](providers.md) for Copilot App settings and current discovery evidence.

Provider-specific features are not inferred by Mallet. Discovery, permission prompts, billing and telemetry remain owned by the active client and account. Mallet should not require MCP, hooks or network access.

## Execution model

1. Read the request and project instructions.
2. Discover scope, existing delivery and required checks.
3. Apply the smallest relevant shared skill.
4. Use deterministic tools for validation.
5. Use independent review only for material risk or complexity.
6. Report evidence, verification gaps and authorization boundaries.

No shell guard or prompt-only policy is a substitute for provider sandboxing and service authorization.
