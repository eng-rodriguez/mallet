# Legacy reference review

Compared the skill and guide trees with `software-factory` at `213a90f804a8395a747e8e894959c0bc573f2baf` using read-only comparisons. The directories matched before Mallet's relative links to the relocated guides were repaired. The six delivery template files match their copies under `legacy-skills/devsecops-gha/templates/`. The root MIT license matches the source license, including Josue Rodriguez's copyright notice. See [notices](../THIRD_PARTY_NOTICES.md).

| Legacy material | Disposition |
|---|---|
| `factory-lite`, `feature-factory`, `build-with-tests`, `change-scope`, `explore` | Shared instructions plus the delivery, engineering and review skills cover the applicable principles. Legacy command chains, approval scripts and repair quotas stay with the old factory. |
| `onboard-project`, `workspace-context`, `stack-context`, `adr` | Use project profiles, repository-native checks and project ADR conventions. Legacy scaffolding can modify ownership, workflows and provider instructions and should stay dormant. |
| Six `principles-*` skills, Django and React | Engineering guidance applies generically. Use applicable details after checking the actual stack and project conventions. Book-inspired ML guidance warrants source and attribution review before extraction. |
| Containers, Kubernetes, Terraform, Flux and Argo CD | Platform and GitOps cover shared operations and evidence. Reuse detailed examples only in a matching project and after reviewing tool versions, ownership and service boundaries. |
| `closing-notes`, `pr-format`, authorship, diagrams and verification | The core uses evidence-based drafts and project conventions. Legacy word caps, fixed PR sections and authorship rules may conflict with local policy. |
| `devsecops-gha` and the two delivery template copies | Retained for traceability. Use `legacy-skills/devsecops-gha/templates/` when inspecting the original skill's linked files. Neither copy is installed. |

The templates embed GitHub Actions references and assume a particular deployment topology. Before a project adopts them, review action provenance and licenses, transitive downloads, organizational allowlists, checkout credentials, trigger and fork behavior, path filters, branch protections, environment approvals and runner isolation. Keep an existing delivery owner in place. The templates can publish GHCR images, sign with OIDC, plan/apply Terraform, upload saved plans, use Azure federated identity, operate on Kubernetes and run a DAST scan. Treat each as a distinct permission and data exposure review. In particular, restricting a repository to private visibility does not prove that every Actions artifact reader may read a saved plan.

Keep work identity, project knowledge, protected settings and data on their authorized side of the work/personal boundary. The source license covers the copied repository material; third-party actions, tools, linked documentation and organization-specific reuse each require their own review. The migration review clears local evaluation of the installed core. Production adoption of legacy automation remains project-specific.

The installed skills include focused React, Django, container, Kubernetes/Helm, Terraform, GitHub Actions, Flux and Argo CD references adapted from these sources. See [legacy component review](legacy-adoption.md) for hooks and agents.
