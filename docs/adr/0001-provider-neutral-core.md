# ADR 0001: Provider-neutral core

## Status

Accepted

## Decision

Keep shared instructions and skills in `core/` and project them to provider-native locations during installation.

## Consequences

This minimizes duplication while accepting deliberate snapshot updates. Provider discovery and runtime behavior remain client-owned. Codex may use the AGENTS projection in a future adapter.
