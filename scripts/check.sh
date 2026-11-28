#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."

if ! yq --version 2>/dev/null | grep -q 'mikefarah/yq.*version v4\.'; then
  echo "The YAML contract tests require Mike Farah yq v4." >&2
  exit 1
fi

PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -v
