#!/usr/bin/env python3
"""Create separate personal instruction files for Claude Code and Copilot."""
import argparse
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def install(home):
    content = (ROOT / "core/instructions.md").read_text()
    targets = {
        home / ".claude/rules/mallet.md": content,
        home / ".copilot/instructions/mallet.instructions.md":
            "---\napplyTo: '**'\n---\n\n" + content,
    }
    conflicts = [path for path, expected in targets.items()
                 if path.is_symlink() or (path.exists() and path.read_text() != expected)]
    if conflicts:
        raise ValueError("Review existing Mallet instruction files before updating: "
                         + ", ".join(str(path) for path in conflicts))
    for path, expected in targets.items():
        if not path.exists():
            path.parent.mkdir(parents=True, exist_ok=True)
            with path.open("x") as output:
                output.write(expected)
    return list(targets)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--home", type=Path, default=Path.home(),
                        help="User home directory (defaults to the current user)")
    args = parser.parse_args()
    try:
        for path in install(args.home):
            print(path)
    except (OSError, ValueError) as error:
        parser.exit(1, f"{error}\n")


if __name__ == "__main__":
    main()
