#!/usr/bin/env python3
"""Install Mallet's shared content into a project without replacing files."""
import argparse
import fcntl
import hashlib
import json
import os
from pathlib import Path
import sys
from tempfile import NamedTemporaryFile

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ".mallet/install.json"


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def write_snapshot(target, content):
    target.parent.mkdir(parents=True, exist_ok=True)
    with NamedTemporaryFile(dir=target.parent, delete=False) as temporary:
        staged = Path(temporary.name)
        try:
            temporary.write(content)
            temporary.close()
            if target.exists():
                staged.chmod(target.stat().st_mode & 0o777)
            staged.replace(target)
        finally:
            staged.unlink(missing_ok=True)


def build_entries(project, provider):
    entries = []
    if provider in ("both", "copilot", "codex"):
        entries.append((ROOT / "core/instructions.md", project / "AGENTS.md"))
    if provider in ("both", "claude"):
        entries.append((ROOT / "core/instructions.md", project / "CLAUDE.md"))
    for skill in sorted((ROOT / "core/skills").iterdir()):
        if not skill.is_dir():
            continue
        files = sorted(path for path in skill.rglob("*") if path.is_file())
        for source in files:
            relative = source.relative_to(skill)
            if provider in ("both", "copilot"):
                entries.append((source, project / ".github/skills" / skill.name / relative))
            if provider in ("both", "claude"):
                entries.append((source, project / ".claude/skills" / skill.name / relative))
            if provider == "codex":
                entries.append((source, project / ".agents/skills" / skill.name / relative))
    return entries


def install(project, check=False, update=False, provider="both"):
    project = project.resolve()
    if not project.is_dir():
        raise ValueError(f"Project directory does not exist: {project}")
    if provider not in ("both", "copilot", "claude", "codex"):
        raise ValueError("Provider must be one of: both, copilot, claude, codex")

    # Serialize Mallet invocations without adding a lock file to the project.
    descriptor = os.open(project, os.O_RDONLY)
    try:
        fcntl.flock(descriptor, fcntl.LOCK_SH if check else fcntl.LOCK_EX)
        return install_locked(project, check, update, provider)
    finally:
        os.close(descriptor)


def install_locked(project, check, update, provider):
    entries = build_entries(project, provider)
    manifest_path = project / MANIFEST
    for path in [manifest_path, *(target for _, target in entries)]:
        for component in (path, *path.parents):
            if component == project:
                break
            if component.is_symlink() or (component != path and component.exists() and not component.is_dir()):
                raise ValueError(f"Invalid installation path: {component}")

    manifest = None
    if manifest_path.exists():
        try:
            manifest = json.loads(manifest_path.read_text())
        except json.JSONDecodeError as error:
            raise ValueError(f"Invalid Mallet manifest: {manifest_path}: {error}") from error
        if (not isinstance(manifest, dict) or manifest.get("version") != 1
                or not isinstance(manifest.get("targets"), dict)
                or any(not isinstance(record, dict) or not isinstance(record.get("source_sha256"), str)
                       for record in manifest["targets"].values())):
            raise ValueError(f"Invalid or unsupported Mallet manifest: {manifest_path}")

    if update:
        if manifest is None:
            raise ValueError("No Mallet manifest found; rerun installation after reviewing existing files")
        conflicts = []
        targets = manifest.get("targets", {})
        for _, target in entries:
            relative = str(target.relative_to(project))
            recorded = targets.get(relative)
            if not target.exists() and recorded is None:
                continue
            if (not target.is_file() or recorded is None
                    or sha256(target) != recorded["source_sha256"]):
                conflicts.append(target)
        if conflicts:
            raise ValueError("Unmanaged, missing or locally modified files require review:\n"
                             + "\n".join(str(p) for p in conflicts))
    else:
        if manifest is not None:
            raise ValueError("Mallet is already installed; use --update to add or refresh a projection")
        conflicts = [target for _, target in entries if target.exists() or target.is_symlink()]
        if conflicts:
            raise ValueError("Existing files require manual integration:\n" + "\n".join(str(p) for p in conflicts))

    snapshots = [(target, source.read_bytes()) for source, target in entries]
    if not check:
        targets = dict(manifest["targets"]) if manifest else {}
        written = {}
        for target, content in snapshots:
            relative = str(target.relative_to(project))
            targets[relative] = {
                "source_sha256": hashlib.sha256(content).hexdigest(),
                "provider": provider,
            }
        manifest_content = (json.dumps({
            "version": 1,
            "provider": provider,
            "targets": targets,
        }, indent=2, sort_keys=True) + "\n").encode()
        try:
            for target, content in [*snapshots, (manifest_path, manifest_content)]:
                previous = target.read_bytes() if target.exists() else None
                if previous != content:
                    write_snapshot(target, content)
                    written[target] = previous
        except OSError as error:
            recovery_errors = []
            for target, previous in reversed(written.items()):
                try:
                    if previous is None:
                        target.unlink()
                    else:
                        write_snapshot(target, previous)
                except OSError as recovery_error:
                    recovery_errors.append(str(recovery_error))
            if recovery_errors:
                raise ValueError("Installation failed and rollback needs review: "
                                 + "; ".join(recovery_errors)) from error
            raise
    return len(entries)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project", type=Path)
    parser.add_argument("--check", action="store_true", help="Check for conflicts without writing")
    parser.add_argument("--update", action="store_true", help="Update only targets unchanged since installation")
    parser.add_argument("--provider", choices=("both", "copilot", "claude", "codex"),
                        default="both", help="Provider-native locations to install")
    args = parser.parse_args()
    try:
        count = install(args.project, args.check, args.update, args.provider)
    except (OSError, ValueError) as error:
        print(error, file=sys.stderr)
        return 1
    print(f"{'Can install' if args.check else 'Installed'} {count} files")
    return 0


if __name__ == "__main__":
    sys.exit(main())
