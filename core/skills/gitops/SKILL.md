---
name: gitops
description: Work on Flux or Argo CD desired-state changes while preserving existing delivery ownership.
user-invocable: false
---

Identify the effective repository, watched branch or ref, path, destination and controller policy. Preserve existing values sources, environment boundaries and promotion behavior. Render or validate with project tools when available. For promotions, trace the exact artifact digest or revision and explain controller implications. Do not rebuild, push, merge, access a cluster or trigger reconciliation unless authorized. Distinguish synthetic evidence from live convergence.

For the active controller, read the [Flux](references/flux.md) or [Argo CD](references/argo-cd.md) reference.
