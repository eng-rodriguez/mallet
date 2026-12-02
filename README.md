# Mallet

Mallet is a lightweight, reusable software engineering factory for GitHub Copilot and Claude Code. Describe the work in your normal conversation. Mallet selects relevant guidance and uses your project's existing tools.

## Use

For the desktop apps, see [install Mallet in the desktop apps](docs/install-apps.md).

Mallet is available as a local plugin for Claude Code and GitHub Copilot. Register this checkout as a marketplace and install `mallet@mallet-local` in the client. In Claude Code, run these commands in the session:

```text
/plugin marketplace add /Users/josue/Developer/internal/repos/mallet
/plugin install mallet@mallet-local
```

In Copilot VS Code, use **Chat: Install Plugin from Source** and select the Mallet folder. Copilot CLI also supports `copilot plugin marketplace add /path/to/mallet` followed by `copilot plugin install mallet@mallet-local`. Start a new session after installation. Local marketplace installations read this checkout. The client may cache other installation sources and require an update or reinstall.

The plugin makes skills available on demand. Clients decide when to load them. Run `python3 scripts/install-user-instructions.py` to create separate personal Claude and Copilot instruction files with the [shared guidance](core/instructions.md). The command preserves existing instruction files and refuses to replace a changed Mallet file. Restart the client session and inspect its loaded instructions. Personal instructions may be subject to client settings and managed policy. The optional `python3 scripts/install.py /path/to/project` command creates project-local instruction and skill snapshots and refuses conflicts. The default targets Copilot and Claude. Use `--provider codex` for Codex.

See [examples of Mallet commands and requests](docs/examples.md). Ask for a code review, paste a Jira ticket, or request a change. For larger work, ask for a delivery plan. For Jira updates, request a concise draft and review it before posting. Model selection follows the client and account settings. Ask for a model recommendation when needed. Choose Haiku for suitable bounded work, Sonnet for typical engineering and Opus when complexity or risk warrants it.

Edit the example profile in `examples/project.md` to suit the project. Keep credentials and sensitive environment details outside shared files. Use your client permissions, sandbox, organization policy, and service-side access controls.

Run `bash scripts/check.sh` with Python 3, Git and Mike Farah yq v4 to validate the installer, repository and evaluation fixtures. See [docs/architecture.md](docs/architecture.md) for the system model and [docs/migration.md](docs/migration.md) for Gate 3 migration and rollback.

## Provenance

The `reference/` directory contains material migrated from software-factory, copyright Josue Rodriguez, under the MIT license in `LICENSE.md`. It is reference material and is not installed or automatically loaded.
