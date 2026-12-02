# Migration and Gate 3 readiness

Gate 3 is not complete until the replacement has live-client evidence and this repository has no unresolved migration blocker.

## Migration sequence

1. Use the retained `reference/` material to review legacy capabilities.
2. Review the [legacy reference audit](reference-review.md) and applicable project policy.
3. Install Mallet into a disposable project and run `--check`.
4. Review conflicts before manual integration.
5. Use provider-native locations and no unsupported hook, MCP or model configuration.
6. Run deterministic fixtures and live representative client sessions.
7. Record migration evidence, actual client versions and unavailable measurements.
8. Record the outcome of any remaining remote repository cleanup separately.

## Installation and update

```shell
python3 scripts/install.py /path/to/project
python3 scripts/install.py --check /path/to/project
python3 scripts/install.py --update /path/to/project
```

Normal installation refuses existing targets. `--update` requires `.mallet/install.json` and refuses unmanaged, missing or locally modified targets. Use `--update --check` to preview an update or an additional projection. Both AGENTS and CLAUDE projections may coexist for mixed-provider projects. Review duplicate discovery and any existing Copilot instruction file in the active client. Mallet serializes its own runs on macOS/Linux and replaces files individually. After an interrupted run, compare the manifest and Git diff to the reviewed pre-install state before retrying.

Use `--provider copilot`, `--provider claude`, or `--provider codex` when only one projection is desired. `both` is the default.

## Migration checklist

- Existing instructions were manually merged. Files manually integrated outside installer ownership need manual updates.
- Existing project delivery workflows were inventoried and preserved.
- Provider discovery was tested in each available client.
- Client versions and resolved models were recorded.
- Allowed Kubernetes/cloud reads were exercised through authorized access.
- Mutations and denied operations were classification-tested.
- Ticket, closing-note, review and application workflows were evaluated.
- CI and GitHub Actions behavior was tested.
- Cost and timing measurements were compared where native telemetry is available.
- Rollback procedure was rehearsed in a disposable repository.

## Rollback

Stop using the Mallet projection and restore project instructions and provider skill directories from the reviewed pre-migration state or Git. `.mallet/install.json` is evidence of targets managed by Mallet but is not an automatic backup. Remove only Mallet-owned targets after review; do not use broad deletion when project files may have been customized.

If an update conflict occurs, leave the target unchanged and manually merge the current Mallet source. The reviewed legacy skills, guides and templates remain under `reference/`.

## Decommissioning

On December 1, 2026, the owner authorized cleanup and the local checkout at `/Users/josue/Developer/tmp/software-factory` was removed. Before removal it was clean and had no commits outside its recorded remote branches. GitHub could not resolve `eng-rodriguez/software-factory` through the active account, so the remote repository status is unknown. No GitHub repository was deleted or archived.
