---
name: bugfix
description: Implement a bug fix or small feature from a description or ticket.
user-invocable: false
disable-model-invocation: true
---

Identify the expected behavior and relevant acceptance criteria. Inspect the affected code, existing tests and user changes. Make a focused change that follows project conventions and preserves existing behavior outside the request. Validate the change with relevant project checks and report actual results and gaps. Use the engineering, platform, GitOps or security skills when applicable. Preserve existing delivery ownership and follow authorization and environment policy.

When authorized to commit, use a single-line Conventional Commits message and verify the Git author and committer match the user's approved identity. Omit AI attribution. Prefer Haiku for suitable bounded tasks and Sonnet for typical engineering. Use Opus when complexity or risk warrants it.
