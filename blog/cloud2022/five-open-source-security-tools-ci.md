# Five open source security scanners, picked after testing hundreds

Conf42 Blog, 2026-12-22. https://www.conf42.com/blog/cloud2022/five-open-source-security-tools-ci

In short: Aviram Shmueli (Jit) at Conf42 Cloud Native 2022 on the five open source security tools Jit chose for SCA, secrets, IaC, DAST and containers

For every security problem there are dozens of open source tools, and most comparison posts never ran them. At Conf42 Cloud Native 2022, Aviram Shmueli, co-founder and CPO of Jit, shares the shortlist his team arrived at after researching and trying hundreds of tools on real projects while building Jit's continuous security platform: one pick for each of five categories, and a GitHub Actions pipeline that runs all five in parallel.

## How did they judge the tools?

The criteria are worth stealing for your own bake-off: a high true positive rate with few false positives, usability and output that makes sense, easy CI integration, a large community and regular maintenance, a reputable company behind the tool (it tends to create a standard), GitHub stars as a popularity signal, and free licensing with a preference for permissive ones such as MIT and Apache.

He calls the approach minimum viable security: a few simple controls baked into config files, apps and CI/CD.

## The five picks

| Category | Contestants | Pick |
|---|---|---|
| Dependency check (SCA) | Retire.js, OWASP Dependency-Check, npm audit | OWASP Dependency-Check |
| Secret detection | git-secrets (AWS Labs), detect-secrets (Yelp), Gitleaks | Gitleaks |
| Infrastructure as code | Checkov (Bridgecrew), KICS (Checkmarx), tfsec (Aqua Security) | KICS |
| Runtime (DAST) | OWASP ZAP, Nikto, Arachni | ZAP |
| Container scanning | Trivy (Aqua), Clair (Quay) | Trivy |

The reasons, briefly:

- **OWASP Dependency-Check** for efficacy and ease of use. On a project using adm-zip, the Node.js zip library, it flags three critical CVEs.
- **Gitleaks** for its detection rate, CI friendliness, almost 100 contributors and reports in several formats. It finds secrets through many regular expressions plus entropy; his sample AWS key matches the AWS access token rule.
- **KICS**, in a category where he says all three tools are great, for an exceptional detection rate and for severity ratings, which help DevOps people who are not security experts prioritise. A Terraform module with unencrypted EBS data comes back as medium, with a description and fix guidance.
- **ZAP**, around for over a decade, for authenticated and unauthenticated scanning, API scanning, fuzzing and a large community. It catches a missing Content-Security-Policy header.
- **Trivy** for efficacy and easy CI integration; it finds a vulnerable library in an image based on Debian 11.3.

## What does the pipeline look like?

A GitHub Actions workflow triggered on push, with five jobs running in parallel: Gitleaks, ZAP, KICS, Dependency-Check and Trivy. One whitespace commit later, the secret scanner reports a password in the Dockerfile on line eight (without printing the secret), KICS reports an unencrypted DynamoDB table as medium, and the Dependency-Check report lands as an artifact. The demo repo is public.

"And it's very possible to build an entire security program only by using open source solutions," Aviram Shmueli said at Conf42 Cloud Native 2022. Jit's pitch, in the last minute, is the layer on top: managing the security plan, automating it and putting findings into the pull request instead of making developers dig through each tool's CI output.

## Who should watch

Small teams setting up their first security checks in CI and wanting a defensible default per category. It is a short talk; the table above is most of the value, the demo is the proof it runs.

## Related Conf42 talks

- David Melamed, his co-founder, on [Open Policy Agent as a control engine](https://www.conf42.com/Cloud_Native_2022_David_Melamed_open_policy_agent_control_engine) for the output of these tools, from the same event.
- Dewan Ahmed on [securing repos with Gitleaks](https://www.conf42.com/DevSecOps_2024_Dewan_Ahmed_securing_gitleaks_repos_secret) at Conf42 DevSecOps 2024.
- Safeer C M on [open source SAST with Semgrep](https://www.conf42.com/DevSecOps_2025_Safeer_C_M_sast_open_source_semgrep) at Conf42 DevSecOps 2025.

[Watch Aviram Shmueli's talk](https://www.conf42.com/Cloud_Native_2022_Aviram_Shmueli_5_open_source_security_tools)

[Watch the talk on YouTube](https://youtu.be/o_ehBtW1mj0).

## Watch the talk

[5 Open Source Cloud Native Security Tools All Devs Should Know About](https://www.conf42.com/Cloud_Native_2022_Aviram_Shmueli_5_open_source_security_tools) at Conf42 Cloud Native 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
