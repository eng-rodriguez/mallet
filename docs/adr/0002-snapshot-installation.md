# ADR 0002: Snapshot installation with conflict protection

## Status

Accepted

## Decision

Installation refuses existing files and records managed target hashes. Updates affect only unchanged installed targets.

## Consequences

Mallet is predictable and protects project edits, at the cost of manual merging for customized instructions and skills.
