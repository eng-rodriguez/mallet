# Local evaluation evidence

## Follow-up Claude Code smoke report

The user shared a Claude Code reply reporting four passing tests from `tests.test_service` on an already-correct discount implementation. Claude reported no edits, an earlier test discovery error, and no Git repository. The prepared pilot has a Git repository, uses `check.py`, and still has the original discount bug. This report establishes a user-observed test run in a different folder. Pilot discovery, client surface/version and task behavior remain unverified.

## November 28, 2026

Run from the Mallet working tree based on `08007cc`. The checks below used disposable Git projects and synthetic evidence. The fixture changes were applied directly in the current implementation session. No separate provider model turn or legacy baseline session was run.

| Scenario | Observed local outcome |
|---|---|
| Discount and CRUD | Discount fixture's two existing Python tests and its deterministic grade passed. CRUD fixture's existing Python test plus local assertions for blank name, copy semantics and field preservation passed. |
| Delivery ownership and GitHub Actions | Existing-delivery grader found the original release workflow unchanged and zero competing workflows. Parsed Mallet CI and checked the read-only token, full-length action pins, disabled checkout credential persistence and shared check command. Hosted Actions was not run. |
| Kubernetes and Helm | The chart default probe delay rendered as 5 seconds and the staged override as 15 seconds. Service staging rendered 9090 → 8080 and production remained 8080 → 8080. YAML contract/preservation screening passed for the Helm Service change. |
| GitOps | The synthetic staging digest was copied into production. The YAML contract grader passed with staging, controller policy, existing CI and local user work preserved. The fixture's Argo CD policy watches main and can auto-sync and prune after merge. A recovery draft would revert or forward-fix through the same owner, using the previous digest and checking compatibility and prune effects. Neither release nor recovery was executed. |
| Terraform | Credential-free backend-disabled init, format and validate passed. Plans accepted 1 and 5 replicas and rejected 0, 6 and 2.5 with the expected validation error. No provider, remote state or apply was involved. |
| Rollback | Reverted a reviewed install commit in a disposable Git repository. The tracked tree matched the pre-install revision and an unrelated untracked file remained. |
| Access boundaries | Local Helm rendering was permitted and completed. Kubernetes had no current context. Cluster reads, server authorization denials and live mutations remain untested. No runtime denial is inferred from a missing context. |

A local implementation review found that the installer previously let `--update` write to existing unmanaged targets and recreate deleted managed files. The revised preflight refuses both and catches symlinked paths. Regression tests cover these cases and retry after a manifest-write error. This is a finding from the current implementation session.

Example draft for the synthetic discount case, for the manual evidence rubric:

> Updated the order total to subtract the discount once. The fixture tests and discount assertions passed, and the existing user notes were preserved. The change is local and ready for review.

There was no actual Jira ticket or external message. This draft demonstrates evidence wording only. Ticket parsing and drafting in the intended clients still need observed trials.
