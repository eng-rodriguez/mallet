# Project and environment profiles

Profiles are optional and must contain no credentials or confidential knowledge.

## Personal profile

- macOS M1 Pro
- Colima and Docker
- project-specific languages and stacks
- GitHub Actions
- keep personal repositories and identities isolated
- personal Claude and Codex subscriptions are separate from professional usage

## Professional profile

- macOS M3 Max
- Docker Desktop
- GitHub Actions
- primary Nutanix NKP on-premises
- Azure failover
- Flux CD, with Argo CD only if evidenced in a project
- Azure uses token login
- on-premises uses SSH tunnels and kubeconfigs
- account for professional usage within the approved budget through native billing controls

## Project profile fields

Use [examples/project.md](../examples/project.md) to record stack, checks, architecture, delivery owner, recovery, environment access and model tier. Omit access tokens and secret values. Describe network and identity requirements in terms of approved mechanisms.
