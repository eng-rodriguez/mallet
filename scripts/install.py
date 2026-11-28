#!/usr/bin/env python3
"""Install Mallet's shared content into a project without replacing files."""
import argparse
from pathlib import Path
import shutil
import sys

ROOT = Path(__file__).resolve().parents[1]


def install(project, check=False):
    project = project.resolve()
    if not project.is_dir():
        raise ValueError(f"Project directory does not exist: {project}")
    entries = [
        (ROOT / "core/instructions.md", project / "AGENTS.md"),
        (ROOT / "core/instructions.md", project / "CLAUDE.md"),
    ]
    for skill in sorted((ROOT / "core/skills").iterdir()):
        if skill.is_dir():
            for provider in (".github", ".claude"):
                entries.append((skill / "SKILL.md", project / provider / "skills" / skill.name / "SKILL.md"))
    conflicts = [target for _, target in entries if target.exists() or target.is_symlink()]
    if conflicts:
        raise ValueError("Existing files require manual integration:\n" + "\n".join(str(p) for p in conflicts))
    if not check:
        for source, target in entries:
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(source, target)
    return len(entries)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project", type=Path)
    parser.add_argument("--check", action="store_true", help="Check for conflicts without writing")
    args = parser.parse_args()
    try:
        count = install(args.project, args.check)
    except (OSError, ValueError) as error:
        print(error, file=sys.stderr)
        return 1
    print(f"{'Can install' if args.check else 'Installed'} {count} files")
    return 0


if __name__ == "__main__":
    sys.exit(main())
