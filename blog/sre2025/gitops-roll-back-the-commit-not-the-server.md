# GitOps: roll back the commit, not the server

Conf42 Blog, 2026-12-02. https://www.conf42.com/blog/sre2025/gitops-roll-back-the-commit-not-the-server

In short: Kowshik Sakinala at Conf42 SRE 2025 on GitOps with Argo CD, Flux and Jenkins X - the four pillars, the pull-request workflow and a pilot-first roadmap.

When a GitOps deployment goes wrong, you don't SSH into the server; you revert the commit. At [Conf42 SRE 2025](https://www.conf42.com/sre2025), Kowshik Sakinala, a senior DevOps engineer who has modernised deployments with Kubernetes, Helm and GitLab CI, makes the case for GitOps as the default way to run infrastructure: Git as the single source of truth, changes through pull requests, and a controller that keeps the cluster matching what is merged.

It is an introductory-to-intermediate talk. If you already run Argo CD across many clusters, the roadmap and challenges sections are the parts to watch. If you are still triggering Terraform by hand, the whole thing is for you.

## Why traditional infra management drifts

Sakinala starts with the familiar failure mode. Even with Terraform or Ansible, infrastructure changes often involve manual triggers, environments that slowly diverge, and poor visibility into what is actually running. The classic symptom: it worked in dev but not in prod. GitOps flips the model by routing infrastructure through the same review, approval and CI/CD flow as application code. He cites the 2023 State of Continuous Delivery report for the claim that around half of organisations had already started using GitOps.

## Four pillars, one loop

His definition is compact. Version control: Git tracks every infrastructure change. Declarative config: you describe the desired state in YAML or HCL. Continuous reconciliation: an agent like Argo CD checks whether the cluster matches Git and fixes drift. Collaboration: infra changes go through pull requests and approvals, bringing dev and ops into one workflow. He calls it infrastructure meeting software engineering principles, which is about right.

The workflow example is concrete. A developer changes a Kubernetes manifest (a memory limit, a new app version), opens a PR, it is reviewed and merged, the GitOps controller picks it up and updates the cluster. Rollback is a Git revert. Everything is versioned and auditable. He used this model on a multi-cluster retail system where every environment stayed in sync with Git, and even hotfixes went through the same path.

## Pick a tool, the idea stays the same

The tooling overview is short and fair. Argo CD has a strong UI showing what is deployed against what is in Git, good for teams starting out. Flux is lighter, integrates well with Kustomize and Helm, and suits GitOps at scale. Jenkins X combines GitOps with CI pipelines. Secrets go through a manager such as HashiCorp Vault or AWS Secrets Manager. Because Kubernetes is already declarative, he describes Kubernetes and GitOps as peanut butter and jelly: you are layering a Git workflow on top of something that already wants desired state, and that covers namespaces, CRDs and more, not just apps.

## Numbers, and where they come from

Sakinala reports that on one of his own projects, post-deployment incidents fell by 40 percent in the first quarter after adopting GitOps, which he puts down to the end of guesswork: everyone knew exactly what was running and when. He also summarises public stories from Spotify (Flux CD plus Backstage for self-service deployments) and Capital One (Argo across thousands of apps). Treat those as his retelling and go to the original sources if you want to quote them.

## Start with one app

The challenges are the honest part: secrets and least-privilege access, multi-repo structure with templating via Helm or Kustomize, and organisational adoption, which needs training, integration with existing CI and some internal marketing. His team started with a small app, got quick wins and spread the results internally.

The roadmap follows from that: assess your current process, pick a pilot app and a GitOps tool, document the wins, scale gradually, and measure deployment frequency, MTTR and incident count. His summary: GitOps is a mindset shift, not just a tool adoption. Looking ahead, he expects AI to predict failing deployments, multi-cloud GitOps across AWS, GCP and on-prem, and GitOps extending to databases and APIs.

## Who should watch

Teams on Kubernetes who still deploy with pipelines that push to clusters, and leads who need a short, structured pitch for GitOps adoption. Seasoned Flux or Argo CD operators can skip to the challenges and roadmap.

## Related Conf42 talks

- [GitOps, Kubernetes and ArgoCD](https://www.conf42.com/Kube_Native_2022_Utibeabasi_Umanah_gitops_argocd), Utibeabasi Umanah (Matrica Labs), Conf42 Kube Native 2022
- [Flux or ArgoCD, which one to choose ?](https://www.conf42.com/DevOps_2023_Ismael_Hommani_Clement_Loiselet_flux_argocd), Ismael Hommani and Clement Loiselet (WeScale), Conf42 DevOps 2023
- [GitOps: yea or nay?](https://www.conf42.com/Site_Reliability_Engineering_2021_Ricardo_Castro_GitOps), Ricardo Castro (FARFETCH), Conf42 SRE 2021

[Watch Kowshik Sakinala's talk](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Kowshik_Sakinala_revolutionizing_infrastructure_management)

[Watch the talk on YouTube](https://youtu.be/dfIBtaoXG5M).

## Watch the talk

[Revolutionizing Infrastructure Management: The Future of GitOps in Modern DevOps](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Kowshik_Sakinala_revolutionizing_infrastructure_management) at Conf42 Site Reliability Engineering (SRE) 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
