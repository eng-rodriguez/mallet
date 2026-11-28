# Mallet

Mallet is a lightweight, reusable software engineering factory for GitHub Copilot and Claude Code. Describe the work in your normal conversation. Mallet selects relevant guidance and uses your project's existing tools.

## Use

Run `python3 scripts/install.py /path/to/project` to install project-local instructions and skills. Review the resulting files before use. The installer refuses to overwrite existing instructions or skills. Use `--check` to preview conflicts. Both providers receive the same skill content.

Ask for a code review, paste a Jira ticket, or request a change. For larger work, ask for a delivery plan. For Jira updates, request a concise draft and review it before posting. Model selection follows the client and account settings.

Edit the example profile in `examples/project.md` to suit the project. Keep credentials and sensitive environment details outside shared files. Use your client permissions, sandbox, organization policy, and service-side access controls.

Run `python3 -m unittest discover -s tests -v` to validate the installer and repository. See `docs/design.md` for policy, integration limitations, and migration guidance.

## Provenance

The `reference/` directory contains material migrated from software-factory, copyright Josue Rodriguez, under the MIT license in `LICENSE.md`. It is reference material and is not installed or automatically loaded.
