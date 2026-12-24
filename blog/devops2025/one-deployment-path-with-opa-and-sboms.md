# One deployment path, with an OPA gate and an SBOM per artifact

Conf42 Blog, 2026-12-06. https://www.conf42.com/blog/devops2025/one-deployment-path-with-opa-and-sboms

In short: Hariharan Ragothaman at Conf42 DevOps 2025 on unifying team-by-team deployments into one pipeline with Xray scans, SBOMs, OPA rules and GitOps.

If every team deploys its own way, nobody can say which artifacts are running or whether they passed the rules. At Conf42 DevOps 2025, [Hariharan Ragothaman](https://www.conf42.com/DevOps_2025_Hariharan_Ragothaman_deployments_governance_securely) (athenahealth on the Conf42 program, AMD by the time he recorded the talk) walked through the unified deployment pipeline his team built to fix that: one path to Kubernetes, with security scans, an SBOM and a policy check before anything ships.

## Where it started: EKS, ECS and homegrown scripts

The starting point will look familiar. Some teams deployed to EKS, some to ECS, some ran their own homegrown strategies. Monitoring could count deployments, but there was no single place to set rules, track vulnerabilities or govern what went out. That fragmentation pushed them into DevSecOps and a push to get everyone onto Kubernetes-style deployments.

## The threats arrive through dependencies

Ragothaman spends a good chunk of the talk on why the pipeline is where security has to live. Modern applications pull third-party components at every stage, so threats split into source threats (unauthorised changes, a compromised repo, building from a modified fork), dependency threats and build threats. He notes that many reported critical CVEs aren't actually exploitable, which is part of why teams drown in findings.

Two newer examples stand out. Machine learning models on public hubs can carry code that runs when the model loads; his slide used a model named, with some irony, totally harmless model. And generative AI tools can hallucinate package names that attackers then register, so the next developer who asks the same question installs the malicious one. Even asking a chatbot explicitly for a secure file endpoint, he showed, still produced code open to path traversal.

## The pipeline, box by box

The architecture is the heart of the talk:

1. A developer writes code with the JFrog Xray plugin in the IDE (he used it in PyCharm and CLion), catching vulnerable dependencies before commit.
2. Jenkins picks up the push to GitHub or Bitbucket via webhook and builds.
3. The artifact lands in Artifactory, where Xray scans it against rules set per target environment, and an SBOM is generated.
4. A deployment orchestrator, which he calls the choreographer of all deployments, asks a compliance advisor service (Open Policy Agent with Rego rules) whether this artifact may go to this environment.
5. If yes, the orchestrator commits the Helm release or Kubernetes manifest to a GitOps repo, and Argo CD or Flux CD applies it.

Underneath, Artifactory folders map to environments with RBAC on each and IAM-restricted access. The point he keeps returning to: this is the zoomed-out view, and every box has its own layer of policy.

## Governance you can audit

The second half maps that pipeline onto governance: auditability (deployment logs in versioned S3), compliance with frameworks like GDPR and HIPAA via tools such as HashiCorp Sentinel or AWS Config rules, clear ownership through RBAC and namespaces (developers in staging, operations in production), policy enforcement with OPA and admission controllers, centralised logging, and continuous monitoring with feedback loops. Governance, he says, is an ongoing process, not a one-time activity.

## Who should watch

Platform and DevSecOps engineers consolidating several deployment styles into one, especially in regulated industries like healthcare. The diagram is the thing to steal; the governance section is a handy checklist for your next audit conversation.

## Related Conf42 talks

- [Ciara Carey on making SBOMs actionable](https://www.conf42.com/DevSecOps_2022_Ciara_Carey_software_bill_of_materials_sboms_actionable) at Conf42 DevSecOps 2022
- [Noaa Barki on Open Policy Agent, Conftest and Gatekeeper in action](https://www.conf42.com/Cloud_Native_2022_Noaa_Barki_open_policy_agent_conftest_gatekeeper_kubernetes_policy_in_action) at Conf42 Cloud Native 2022
- [Bhaskar Bharat Sawant on SBOMs, SLSA and provenance in CI/CD](https://www.conf42.com/DevSecOps_2025_Bhaskar_Bharat_Sawant_supply_chain_ci) at Conf42 DevSecOps 2025

[Watch Hariharan Ragothaman's talk](https://www.conf42.com/DevOps_2025_Hariharan_Ragothaman_deployments_governance_securely)

[Watch the talk on YouTube](https://youtu.be/8DrgMFgzJlY).

## Watch the talk

[Securely Unifying Deployments in an Organization for Increased Governance](https://www.conf42.com/DevOps_2025_Hariharan_Ragothaman_deployments_governance_securely) at Conf42 DevOps 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
