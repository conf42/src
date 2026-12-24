# Put policy as code into every Jenkins stage, starting in warn mode

Conf42 Blog, 2026-12-02. https://www.conf42.com/blog/sre2025/policy-as-code-gates-in-jenkins

In short: Sarathe Krisshnan Jutoo Vijayaraghavan of CGI at Conf42 SRE 2025 on wiring OPA, Conftest and Sentinel checks into Jenkins pipelines from IDE to runtime.

Most breaches in a DevOps shop don't need a zero-day; they need someone to forget to close a port. At [Conf42 SRE 2025](https://www.conf42.com/sre2025), Sarathe Krisshnan Jutoo Vijayaraghavan, a senior consultant at CGI Technologies with 15 years in IT, makes the case for policy as code (PaC) inside Jenkins: write security and compliance rules as versioned code, run them at every pipeline stage, and let the build fail before a misconfiguration ships.

It is a structured, tool-level talk. You get the where (each stage of the lifecycle), the what (Open Policy Agent, Conftest, HashiCorp Sentinel) and a sample Jenkins pipeline, plus the decisions that make PaC livable rather than a wall of red builds.

## Misconfiguration is the threat model

He frames the problem around human error and speed. In infrastructure as code, a small mistake (a public S3 bucket, a forgotten environment variable, a bad firewall rule) replicates across dozens of environments instantly. Manual review can't keep up with modern delivery. The fix is to express the rules in machine-readable form (JSON, YAML, or Rego for OPA), keep them in Git like application code, and run them automatically.

Storing policies in version control is more than hygiene here. It gives auditors who changed what and when, lets you roll a bad policy back, and lets teams propose and review policy changes through pull requests.

## A gate at every stage, not one at the end

The core of the talk walks the lifecycle. At development time, commits are checked for open ports, unencrypted data and non-compliant configs, ideally inside the IDE (VS Code, IntelliJ) so developers see violations before the pipeline does. At build, software composition analysis flags vulnerable libraries, image scans catch containers running as root or with needless open ports, and PaC breaks the build if standards aren't met. At test, SAST, DAST and IAST run, and PaC enforces thresholds such as no critical vulnerabilities. At deploy, Terraform or CloudFormation plans are validated before provisioning. In production, runtime checks and SIEM alerting catch drift such as weak encryption or unauthorized access.

He also puts checks in pull requests, so only compliant code and configs reach the main branch and human reviewers can focus on logic and design.

## Jenkins, because it is already there

Why Jenkins? Mostly because many organisations already run it: plugins for nearly everything, policy checks insertable at any stage, a big community, and no new infrastructure to justify. The sample pipeline is a good template: check out code, run Conftest against the Terraform files, generate a Terraform plan, test the plan against policies again, and only then apply.

The tool roles are clear. OPA is the general-purpose engine with Rego. Conftest specialises in YAML and JSON configs for Kubernetes, Terraform and Helm. Sentinel is built into Terraform, Vault and Consul, so it suits teams already on the HashiCorp stack. Example policies include blocking public S3 buckets, requiring cost-tracking tags on cloud resources, refusing containers that run as root or carry known vulnerabilities, and least-privilege IAM.

## Not every violation should stop the line

The most practical section is on failure handling. Critical issues (a security vulnerability, a compliance breach) stop the pipeline by default. Non-critical ones like code style or minor configuration nits get reported while the pipeline carries on. Failure actions are customisable per policy, which is how you keep security and developer speed on speaking terms.

Compliance reporting closes the loop: automated records of each violation with timestamp, author and the specific policy, which is what GDPR or HIPAA audits ask for. His getting-started advice is the right kind of modest: pick the policies that cover your most common or critical risks, choose tools that fit your stack (OPA for most cases), start in non-production or in warn-only mode before enforcing hard failures, and add policies gradually.

## Who should watch

Platform and DevSecOps engineers running Jenkins who want a concrete map of where policy checks belong. If you are on GitHub Actions or GitLab CI, the stage-by-stage model transfers directly; only the plumbing differs.

## Related Conf42 talks

- [Policy as [versioned] Code - you're doing it wrong](https://www.conf42.com/Incident_Management_2022_Chris_NesbittSmith_policy_as_versioned_code), Chris Nesbitt-Smith (UK Government), Conf42 Incident Management 2022
- [Compliance As Code with Cloud Custodian](https://www.conf42.com/DevSecOps_2021_Ismael_Hommani_Tanguy_Combe_compliance_as_code_cloud_custodian), Ismael Hommani and Tanguy Combe (Wescale), Conf42 DevSecOps 2021
- [Embracing change: Policy-as-code for Kubernetes with OPA and Gatekeeper](https://www.conf42.com/Cloud_Native_2021_Ara_Pulido_poilcyascode_kubernetes_opa_gatekeeper), Ara Pulido (Datadog), Conf42 Cloud Native 2021

[Watch Sarathe Krisshnan Jutoo Vijayaraghavan's talk](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Sarathe_Krisshnan_Jutoo_Vijayaraghavan_enhancing_security_comp)

[Watch the talk on YouTube](https://youtu.be/20VMpHWCpbk).

## Watch the talk

[Enhancing Security and Compliance with Policy as Code (PaC) in Jenkins for DevOps Pipelines](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Sarathe_Krisshnan_Jutoo_Vijayaraghavan_enhancing_security_comp) at Conf42 Site Reliability Engineering (SRE) 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
