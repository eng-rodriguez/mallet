# Gate 3 evidence

## Decision

**Ready for everyday VS Code use. Gate 3 remains open for broader migration.** The user deferred scripted desktop smoke tests. Local projection, update safety, deterministic checks and rollback were exercised on November 28, 2026. Live client behavior, project-specific authorization and comparable baseline/replacement trials remain incomplete. The owner authorized local cleanup on December 1, 2026.

## Reported VS Code smoke test

The user reported that Claude Code for VS Code and Copilot Chat in VS Code discovered all nine skills: `closing-notes`, `delivery`, `engineering`, `gitops`, `platform`, `pr-format`, `review`, `security` and `ticket`. They reported four passing smoke tests: discount once, zero discount, zero discount with multiple quantities, and discount not multiplied by quantity. The temporary directory had no Git repository, so `git status` failed independently of the tests and no Git diff was captured. Client versions, selected models, traces, timings and costs were not recorded for these sessions.

## Independently observed discovery

| Surface | Evidence on November 28 |
|---|---|
| Copilot CLI 1.0.116 | `copilot skill list --json` found nine project skills in each isolated Copilot, Claude and Codex projection. With the default mixed projection it listed nine from `.github/skills`. |
| Claude Code 2.1.332 | The VS Code extension's bundled binary returned all nine commands via stream-JSON initialization in Claude-only and mixed projects. The binary was absent from PATH. |
| Codex app server 0.171.0-alpha.13.2 | `skills/list` returned nine enabled project skills under `.agents/skills` with zero loader errors. `AGENTS.md` was present. Authenticated client behavior and instruction injection remain unvalidated. |
| VS Code 1.148.0 | Installed inventory included built-in Copilot 0.76.0, Claude extension 2.1.332 and OpenAI extension 26.1120.50957. These versions describe the current inventory. |
| Claude Desktop 6.28899.6 | App bundle present. No authenticated local Code session observed. |
| Copilot App | No installed app found in the standard application locations. No app session observed. |

The discovery probes used isolated client configuration and sent no model prompt. See [provider setup](providers.md).

A later Claude Code reply reported four passing tests in a different folder where the calculation already worked. The prepared pilot was checked locally and still contained the bug. The reply did not establish Desktop discovery or completion of the pilot. See the [evaluation record](../evals/local-evidence.md).

## Plugin packaging

The shared local marketplace and plugin installed successfully in isolated Claude Code 2.1.332 and Copilot CLI 1.0.116 configurations. Claude's validator and Copilot's local plugin loader each reported nine skills. These checks used no authenticated model task. The plugin does not automatically apply the shared standing instructions. See [provider integration](providers.md).

## Plugin update

The plugin now includes a model-selection skill and focused technical references. Copilot CLI discovered ten plugin skills and Claude's plugin validator passed. The personal instruction installer created separate Claude and Copilot user files; Copilot CLI listed its personal instruction source. Claude and VS Code have not been observed injecting these files in authenticated sessions. Copilot's file-scoped instruction may only apply when matching files are in context. The model-selection skill recommends a model; the main session's model is still selected by the client.

## Current command discovery

Claude Code 2.1.332 listed the five Mallet commands in an isolated plugin initialization after command consolidation. This checks discovery without an authenticated model task. Copilot user-facing command filtering has not been verified.

## Checks and limits

- `bash scripts/check.sh` passed 18 tests, including update protection, Codex projection, rollback after a failed manifest write, scenario grading and preservation.
- `git diff --check` passed. Mallet CI YAML parsed and key permissions and pinning checks passed locally. Hosted GitHub Actions was not exercised. The current `gh auth status` check returned exit 1.
- The local fixture run verified discount/CRUD behavior, single delivery ownership, Helm readiness and ports, Terraform input boundaries and exact synthetic GitOps digest promotion. Helm `4.3.2+g8346aaa`, Terraform `1.17.2` and yq `4.54.3` were used. The grader leaves engineering and action claims to manual review. See [evaluation evidence](../evals/local-evidence.md).
- Docker client was installed, but its daemon socket was unavailable. Kubernetes client `v1.37.3` had no current context. Go, actionlint and zizmor were absent from PATH. Docker runtime, Go fixture tests, cluster access and those workflow lint/security scans remain blocked.
- Git rollback restored the pre-install tracked tree and preserved unrelated untracked work. All 56 reference files matched their source after normalizing relocated guide links. The license and duplicate templates matched. See the [reference review](reference-review.md) for retained capabilities and organization-policy limits.

## Evidence for future expansion

- Validate authenticated Copilot App and Claude Desktop sessions if those clients are adopted, including discovery and instruction injection. Capture versioned representative VS Code runs with actual models and action traces. Codex remains optional and its authenticated behavior is unverified.
- Exercise permitted reads and observed access denials in an approved nonproduction environment. Capture representative authorized mutations only in an approved target. Confirm the project's delivery owner, organization policy and rollout/recovery process before activating any legacy automation.
- Run paired legacy and Mallet trials for ticket intake, closing notes, code review and representative engineering, CI and platform work. Review actions and record tool calls, tokens, elapsed time and native billing where available. Quality, performance and savings comparisons are currently unavailable.

At the November 28 review, the existing factory checkout was clean. The owner authorized its local removal on December 1, 2026. See [migration](migration.md) for the remote status.
